
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, text

# Locate the project root
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Load environment variables
load_dotenv(PROJECT_ROOT / ".env")

def get_engine():
    """Create and return a PostgreSQL SQLAlchemy engine."""

    database_url = URL.create(
        drivername="postgresql+psycopg2",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        database=os.getenv("DB_NAME")
    )

    engine = create_engine(
        database_url,
        pool_pre_ping=True
    )

    return engine

def test_connection():
    """Test the PostgreSQL database connection."""

    try:
        engine = get_engine()

        with engine.connect() as connection:
            result = connection.execute(
                text("SELECT current_database(), current_user;")
            )

            database, user = result.fetchone()

            print("PostgreSQL connection successful!")
            print("Database:", database)
            print("Connected user:", user)

        engine.dispose()

    except Exception as error:
        print("Database connection failed!")
        print("Error:", error)