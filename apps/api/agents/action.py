from __future__ import annotations
from typing import Dict, Any


# Simulation only: mark as executed and compute the new status message.


def action_step(plan: Dict[str, Any]):
	total = sum(s["amount"] for s in plan.get("sources", []))
	remaining = max(0.0, plan.get("amount_needed", 0.0) - total)
	return {
		"executed": True,
		"transfers": plan.get("sources", []),
		"target": plan.get("target"),
		"covered": round(total, 2),
		"remaining": round(remaining, 2),
		"note": "Budget transfer simulated; no real systems touched."
	}