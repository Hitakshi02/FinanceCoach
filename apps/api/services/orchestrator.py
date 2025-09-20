import uuid
from ..db.models import Alert, AgentRun, dumps
from ..agents.analyst import analyst_step


# Minimal pipeline: ANALYST → create alerts + trace


def run_pipeline(session, period: str):
	run_id = str(uuid.uuid4())
	anomalies = analyst_step(session, period)

	created = []
	for a in anomalies:
		alert = Alert(
			kind=a["kind"],
			department=a["department"],
			category=a["category"],
			period=a["period"],
			details=dumps(a["details"]),
			status="open",
		)
		session.add(alert)
		session.flush() # get alert.id

		trace = AgentRun(
			run_id=run_id,
			agent="analyst",
			input=dumps({"period": period}),
			output=dumps(a),
		)
		session.add(trace)
		created.append({"id": alert.id, **a})

	return {"run_id": run_id, "alerts": created}