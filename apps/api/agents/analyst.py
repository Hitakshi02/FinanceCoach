from sqlalchemy import select
from ..db.models import Budget, Spend


THRESHOLD_PCT = 0.20 # 20% over allocated


# Return list of anomaly dicts
# {kind, department, category, period, details:{allocated, actual, delta, pct_over}}


def analyst_step(session, period: str):
    budgets = session.execute(
        select(Budget).where(Budget.period == period)
    ).scalars().all()
    spend = session.execute(
        select(Spend).where(Spend.period == period)
    ).scalars().all()

    # index budgets by (dept,cat)
    bmap = {(b.department, b.category): b for b in budgets}
    anomalies = []

    for s in spend:
        key = (s.department, s.category)
        if key not in bmap:
            continue
        b = bmap[key]
        limit = b.allocated * (1 + THRESHOLD_PCT)
        if s.actual > limit:
            delta = s.actual - b.allocated
            pct_over = (s.actual / b.allocated) - 1.0 if b.allocated else 0.0
            anomalies.append({
                "kind": "overspend",
                "department": s.department,
                "category": s.category,
                "period": period,
                "details": {
                    "allocated": b.allocated,
                    "actual": s.actual,
                    "delta": delta,
                    "pct_over": round(pct_over, 3)
                }
            })
    return anomalies