
from sqlalchemy import text
from app.database import engine


def test_postgresql_connection():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT version()"))

        version = result.scalar()

        assert version is not None
        assert "PostgreSQL" in version
