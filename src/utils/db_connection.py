
import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from sqlalchemy import URL, create_engine, text

PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Load local .env when available.
load_dotenv(PROJECT_ROOT / ".env")


def get_engine():
    """Create a PostgreSQL engine for local or cloud deployment."""

    # Prefer Streamlit Cloud secrets when configured.
    try:
        config = st.secrets["database"]
    except (FileNotFoundError, KeyError):
        config = {
            "user": os.getenv("DB_USER"),
            "password": os.getenv("DB_PASSWORD"),
            "host": os.getenv("DB_HOST"),
            "port": os.getenv("DB_PORT", "5432"),
            "dbname": os.getenv("DB_NAME"),
        }

    required_fields = ["user", "password", "host", "dbname"]
    missing = [
        field for field in required_fields
        if not config.get(field)
    ]

    if missing:
        raise ValueError(
            f"Missing database configuration: {', '.join(missing)}"
        )

    database_url = URL.create(
        drivername="postgresql+psycopg2",
        username=config["user"],
        password=config["password"],
        host=config["host"],
        port=int(config.get("port", 5432)),
        database=config["dbname"],
    )

    return create_engine(
        database_url,
        pool_pre_ping=True,
        connect_args={"sslmode": "require"}
        if config.get("sslmode") == "require"
        else {},
    )


def test_connection():
    """Test the PostgreSQL database connection."""

    engine = None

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

    except Exception as error:
        print("Database connection failed!")
        print("Error:", error)

    finally:
        if engine is not None:
            engine.dispose()
