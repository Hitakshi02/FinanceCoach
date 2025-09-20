from fastapi import APIRouter, HTTPException
from pathlib import Path
import csv
from sqlalchemy import delete
from apps.api.db.models import get_session, Budget, Spend

router = APIRouter(prefix="/ingest", tags=["ingest"])

def _resolve(p: str | Path) -> Path:
    p = Path(p).expanduser()
    return p if p.is_absolute() else (Path.cwd() / p)

@router.post("/csv")
def ingest_csv(budgets_path: str, spend_path: str):
    bp, sp = _resolve(budgets_path), _resolve(spend_path)
    if not (bp.is_file() and sp.is_file()):
        raise HTTPException(400, detail="CSV paths not found")

    n_bud = n_spd = 0
    with get_session() as s:
        # idempotent demo: clear existing rows
        s.execute(delete(Budget))
        s.execute(delete(Spend))

        # ---- budgets (with department) ----
        with bp.open(newline="") as f:
            r = csv.DictReader(f)
            need = {"department", "category", "period", "allocated"}
            if not (need <= set(map(str.strip, r.fieldnames or []))):
                raise HTTPException(400, detail=f"budgets.csv must have columns {need}")
            for row in r:
                s.add(Budget(
                    department=row["department"].strip(),
                    category=row["category"].strip(),
                    period=row["period"].strip(),
                    allocated=float(row["allocated"]),
                ))
                n_bud += 1

        # ---- spend ----
        with sp.open(newline="") as f:
            r = csv.DictReader(f)
            need = {"department", "category", "period", "actual"}
            if not (need <= set(map(str.strip, r.fieldnames or []))):
                raise HTTPException(400, detail=f"spend.csv must have columns {need}")
            for row in r:
                s.add(Spend(
                    department=row["department"].strip(),
                    category=row["category"].strip(),
                    period=row["period"].strip(),
                    actual=float(row["actual"]),
                ))
                n_spd += 1

    return {"budget_rows": n_bud, "spend_rows": n_spd}




