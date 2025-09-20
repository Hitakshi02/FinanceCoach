from fastapi import APIRouter
from sqlalchemy import select
import uuid

from ..db.models import get_session, Alert, dumps
from ..agents.analyst import analyst_step

router = APIRouter(prefix="/alerts", tags=["alerts"])

@router.post("/run-analysis")
def run_analysis(period: str):
    run_id = str(uuid.uuid4())
    created = 0

    with get_session() as s:
        anomalies = analyst_step(s, period)  # uses your THRESHOLD_PCT logic
        for a in anomalies:
            s.add(Alert(
                kind=a["kind"],
                department=a["department"],
                category=a["category"],
                period=a["period"],
                details=dumps(a["details"]),
                status="open",
            ))
            created += 1

    return {"run_id": run_id, "alerts_found": created}

@router.get("")
def list_alerts():
    with get_session() as s:
        rows = s.execute(select(Alert)).scalars().all()
        return [
            {
                "id": r.id,
                "kind": r.kind,
                "department": r.department,
                "category": r.category,
                "period": r.period,
                "details": r.details,
                "status": r.status,
            }
            for r in rows
        ]

