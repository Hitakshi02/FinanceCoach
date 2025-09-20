from __future__ import annotations
from typing import Dict, Any
from sqlalchemy import select
from ..db.models import Budget, Spend


# Heuristic planner: find underutilized buckets within the same department
# and propose a transfer to cover the overspend.


def _underutilized(session, period: str, department: str):
	budgets = session.execute(
		select(Budget).where(Budget.period == period, Budget.department == department)
	).scalars().all()
	spend = session.execute(
		select(Spend).where(Spend.period == period, Spend.department == department)
	).scalars().all()
	smap = {(s.category): s for s in spend}

	buckets = []
	for b in budgets:
		actual = smap.get(b.category).actual if b.category in smap else 0.0
		if actual < b.allocated * 0.8: # <80% used ⇒ underutilized
			buckets.append({
				"category": b.category,
				"available": round(b.allocated - actual, 2)
			})
	# sort descending by available funds
	buckets.sort(key=lambda x: x["available"], reverse=True)
	return buckets




def planner_step(session, anomaly: Dict[str, Any]):
	period = anomaly["period"]
	dept = anomaly["department"]
	needed = max(0.0, anomaly["details"]["delta"]) # amount over allocated

	sources = []
	remaining = needed
	for b in _underutilized(session, period, dept):
		take = min(remaining, b["available"]) if remaining > 0 else 0
		if take > 0:
			sources.append({"category": b["category"], "amount": round(take, 2)})
			remaining -= take
		if remaining <= 0:
			break

	plan = {
		"target": {"department": dept, "category": anomaly["category"]},
		"amount_needed": round(needed, 2),
		"sources": sources,
		"remaining_uncovered": round(max(0.0, remaining), 2),
		"rationale": "Reallocate from underutilized categories within department to cover overspend."
	}
	return plan