from json import loads
from fastapi import APIRouter, HTTPException

from apps.api.agents.action import action_step
from apps.api.agents.compilance import compliance_step
from apps.api.agents.planner import planner_step
from apps.api.db.models import AgentRun, Alert, dumps, get_session
# from ..db.session import get_session  # Add this import based on your project structure
router = APIRouter(prefix="/actions", tags=["actions"])

@router.post("/propose/{alert_id}")
def propose_action(alert_id: int):
	with get_session() as s:
		alert = s.get(Alert, alert_id)
		if not alert:
			raise HTTPException(404, detail="Alert not found")
		anomaly = {
			"kind": alert.kind,
			"department": alert.department,
			"category": alert.category,
			"period": alert.period,
			"details": loads(alert.details),
		}
		plan = planner_step(s, anomaly)
		s.add(AgentRun(run_id=str(alert_id), agent="planner", input=dumps(anomaly), output=dumps(plan)))
		return plan


@router.post("/approve/{alert_id}")
def approve_action(alert_id: int):
	with get_session() as s:
		alert = s.get(Alert, alert_id)
		if not alert:
			raise HTTPException(404, detail="Alert not found")
		# Rebuild plan as in propose (idempotent demo)
		anomaly = {
			"kind": alert.kind,
			"department": alert.department,
			"category": alert.category,
			"period": alert.period,
			"details": loads(alert.details),
		}
		from ..agents.planner import planner_step
		plan = planner_step(s, anomaly)
		verdict = compliance_step(plan)
		s.add(AgentRun(run_id=str(alert_id), agent="compliance", input=dumps(plan), output=dumps(verdict)))
		if not verdict.get("ok"):
			raise HTTPException(400, detail=verdict)
		return {"approved": True, "verdict": verdict}


@router.post("/execute/{alert_id}")
def execute_action_endpoint(alert_id: int):
	with get_session() as s:
		alert = s.get(Alert, alert_id)
		if not alert:
			raise HTTPException(404, detail="Alert not found")
		anomaly = {
			"kind": alert.kind,
			"department": alert.department,
			"category": alert.category,
			"period": alert.period,
			"details": loads(alert.details),
		}
		from ..agents.planner import planner_step
		plan = planner_step(s, anomaly)
		result = action_step(plan)
		if result.get("executed"):
			alert.status = "executed"
		s.add(AgentRun(run_id=str(alert_id), agent="action", input=dumps(plan), output=dumps(result)))
		return result