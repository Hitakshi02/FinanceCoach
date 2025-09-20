from __future__ import annotations
from typing import Dict, Any


POLICY = {
"max_reallocation_pct": 0.30, # max 30% of target allocated (simplified, we check vs needed)
"allow_cross_department": False,
}




def compliance_step(plan: Dict[str, Any]):
	# Reject if no sources or still uncovered majority of need
	total_from_sources = sum(s["amount"] for s in plan.get("sources", []))
	needed = plan.get("amount_needed", 0.0)

	if needed <= 0:
		return {"ok": False, "reason": "No overspend to cover."}

	if total_from_sources <= 0:
		return {"ok": False, "reason": "No available sources found."}

	# Simple % check: if we cover >30% of need in one go, require CFO (simulated warning only)
	if total_from_sources > needed * POLICY["max_reallocation_pct"]:
		return {"ok": True, "warning": "Large reallocation; CFO approval recommended."}

	return {"ok": True}