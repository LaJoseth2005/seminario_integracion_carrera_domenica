# tests/test_infrastructure.py (base de datos de Kiku's Motors)
from sqlalchemy import text

from app.infrastructure.db.database import SessionLocal, engine


def test_database_engine_connects():
    with engine.connect() as conn:
        result = conn.execute(text("SELECT 1"))
        assert result.scalar() == 1


def test_session_local_usable():
    db = SessionLocal()
    try:
        assert db.execute(text("SELECT 1")).scalar() == 1
    finally:
        db.close()