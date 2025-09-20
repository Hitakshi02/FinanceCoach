# apps/api/db/models.py
from __future__ import annotations

import json
import os
from contextlib import contextmanager
from typing import Optional

from sqlalchemy import (
    String,
    Text,
    Float,
    Integer,
    DateTime,
    func,
    create_engine,
)
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    sessionmaker,
    Session,
)

# ---------------- Base ----------------
class Base(DeclarativeBase):
    pass

# ---------------- Models ----------------

class Budget(Base):
    __tablename__ = "budget"

    id: Mapped[int] = mapped_column(primary_key=True)
    department: Mapped[str] = mapped_column(String, index=True)  # NEW
    category: Mapped[str] = mapped_column(String, index=True)
    period: Mapped[str] = mapped_column(String, index=True)      # e.g., 2025Q3
    allocated: Mapped[float] = mapped_column(Float)

    updated_at: Mapped[Optional[str]] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )

class Spend(Base):
    """Actual spend entries (aggregated or transactional)."""
    __tablename__ = "spend"

    id: Mapped[int] = mapped_column(primary_key=True)
    department: Mapped[str] = mapped_column(String, index=True)
    category: Mapped[str] = mapped_column(String, index=True)
    period: Mapped[str] = mapped_column(String, index=True)
    actual: Mapped[float] = mapped_column(Float)

    ts: Mapped[Optional[str]] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )


class Alert(Base):
    """Budget alerts (overspend, anomaly, etc.)."""
    __tablename__ = "alerts"

    id: Mapped[int] = mapped_column(primary_key=True)
    kind: Mapped[str] = mapped_column(String)  # overspend, anomaly
    department: Mapped[str] = mapped_column(String, index=True)
    category: Mapped[str] = mapped_column(String, index=True)
    period: Mapped[str] = mapped_column(String, index=True)
    details: Mapped[str] = mapped_column(Text)  # JSON string
    status: Mapped[str] = mapped_column(String, default="open")

    created_at: Mapped[Optional[str]] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )


class AgentRun(Base):
    """Log of agent executions for traceability."""
    __tablename__ = "agent_runs"

    id: Mapped[int] = mapped_column(primary_key=True)
    run_id: Mapped[str] = mapped_column(String, index=True)
    agent: Mapped[str] = mapped_column(String)  # analyst/planner/compliance/action
    input: Mapped[str] = mapped_column(Text)    # JSON string
    output: Mapped[str] = mapped_column(Text)   # JSON string

    created_at: Mapped[Optional[str]] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

# ---------------- Engine & Session ----------------
# If your app already creates the engine/session elsewhere, delete this block
# and import the engine/SessionLocal from that module.

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./finance.db")

engine = create_engine(
    DATABASE_URL,
    future=True,
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
    expire_on_commit=False,
    future=True,
)

@contextmanager
def get_session() -> Session: # type: ignore
    session = SessionLocal()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()

def init_db() -> None:
    Base.metadata.create_all(engine)

# ---------------- JSON helpers ----------------
def dumps(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))

def loads(s: str):
    return json.loads(s) if s else None
