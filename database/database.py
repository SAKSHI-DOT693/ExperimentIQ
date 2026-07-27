import sqlite3
from pathlib import Path
from typing import Optional

import pandas as pd
import streamlit as st

from utils.logger import setup_logger

logger = setup_logger()

DATABASE_PATH = Path("data") / "experiments.db"


def get_connection() -> sqlite3.Connection:
    """
    Create and return a SQLite database connection.
    """
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DATABASE_PATH)


def create_database() -> None:
    """
    Create the experiments table if it does not already exist.
    """
    try:
        with get_connection() as connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS experiments (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    experiment_name TEXT,
                    model_name TEXT,
                    accuracy REAL,
                    precision REAL,
                    recall REAL,
                    f1_score REAL
                )
                """
            )

        logger.info("Database initialized successfully.")

    except Exception as e:
        logger.exception(f"Database creation failed: {e}")
        raise


def insert_experiment(df: pd.DataFrame) -> None:
    """
    Insert experiment records into the database.
    """
    try:
        with get_connection() as connection:
            df.to_sql(
                "experiments",
                connection,
                if_exists="append",
                index=False,
            )

        logger.info("%d experiment(s) inserted.", len(df))

        st.cache_data.clear()

    except Exception as e:
        logger.exception(f"Insert failed: {e}")
        raise


@st.cache_data
def get_all_experiments() -> pd.DataFrame:
    """
    Retrieve all experiments from the database.
    """
    try:
        with get_connection() as connection:
            return pd.read_sql(
                "SELECT * FROM experiments",
                connection,
            )

    except Exception as e:
        logger.exception(f"Fetch failed: {e}")
        return pd.DataFrame()


def delete_all_experiments() -> None:
    """
    Delete all experiment records.
    """
    try:
        with get_connection() as connection:
            connection.execute("DELETE FROM experiments")

        st.cache_data.clear()

        logger.info("All experiments deleted.")

    except Exception as e:
        logger.exception(f"Delete failed: {e}")
        raise


def get_total_experiments() -> int:
    """
    Return total number of experiments.
    """
    try:
        with get_connection() as connection:
            result = connection.execute(
                "SELECT COUNT(*) FROM experiments"
            ).fetchone()

        return int(result[0])

    except Exception as e:
        logger.exception(f"Count failed: {e}")
        return 0


def get_best_accuracy() -> Optional[float]:
    """
    Return the highest accuracy score.
    """
    try:
        with get_connection() as connection:
            result = connection.execute(
                "SELECT MAX(accuracy) FROM experiments"
            ).fetchone()

        return result[0]

    except Exception as e:
        logger.exception(f"Best accuracy failed: {e}")
        return None


def reset_database() -> None:
    """
    Remove all experiment records.
    """
    delete_all_experiments()

    logger.info("Database reset completed.")