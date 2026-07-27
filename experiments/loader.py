from pathlib import Path
from typing import BinaryIO

import pandas as pd
import streamlit as st

from utils.logger import setup_logger

logger = setup_logger()

# Required CSV Columns
REQUIRED_COLUMNS = (
    "experiment_name",
    "model_name",
    "accuracy",
    "precision",
    "recall",
    "f1_score",
)


@st.cache_data(show_spinner=False)
def load_experiment(uploaded_file: BinaryIO) -> pd.DataFrame:
    """
    Load experiment CSV file.

    Args:
        uploaded_file: Uploaded CSV file.

    Returns:
        pandas.DataFrame

    Raises:
        ValueError: If the CSV cannot be read.
    """

    try:
        df = pd.read_csv(uploaded_file)

        logger.info(
            "CSV loaded successfully | Rows=%d | Columns=%d",
            len(df),
            len(df.columns),
        )

        return df

    except Exception as e:
        logger.exception(f"Failed to load CSV: {e}")

        raise ValueError("Invalid CSV file.") from e


def validate_columns(df: pd.DataFrame) -> list[str]:
    """
    Validate required CSV columns.

    Args:
        df: Experiment DataFrame.

    Returns:
        List of missing columns.
    """

    missing_columns = [
        column
        for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:

        logger.warning(
            "Missing columns detected: %s",
            ", ".join(missing_columns),
        )

    else:

        logger.info("CSV column validation passed.")

    return missing_columns


def validate_empty_dataframe(df: pd.DataFrame) -> bool:
    """
    Check whether dataframe is empty.

    Returns:
        True if dataframe is empty.
    """

    if df.empty:

        logger.warning("Uploaded CSV is empty.")

        return True

    return False