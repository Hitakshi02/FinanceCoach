from fastapi import FastAPI
from .db.models import init_db
from .routers import ingest, alerts, actions


app = FastAPI(title="Agentic Finance Coach API")


@app.on_event("startup")
def on_startup():
	init_db()


app.include_router(ingest.router)
app.include_router(alerts.router)
app.include_router(actions.router)


@app.get("/")
def root():
 return {"ok": True, "service": "agentic-finance-coach"}