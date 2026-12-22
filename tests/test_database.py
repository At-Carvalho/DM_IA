
from sqlalchemy import text

from app.database.session import SessionLocal


def test_database_session():
    with SessionLocal() as session:
        result = session.execute(text("SELECT 1"))

        assert result.scalar() == 1
