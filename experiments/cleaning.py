from typing import Tuple

import pandas as pd

from utils.logger import setup_logger

logger = setup_logger()


NUMERIC_COLUMNS = (
    "accuracy",
    "precision",
    "recall",
    "f1_score",
)


def clean_data(df: pd.DataFrame) -> Tuple[pd.DataFrame, dict]:
    """
    Clean experiment dataset.

    Steps:
        1. Remove duplicate rows.
        2. Remove rows with missing values.
        3. Convert numeric columns.
        4. Remove invalid metric values.

    Args:
        df: Raw experiment dataframe.

    Returns:
        Clean dataframe and cleaning summary.
    """

    try:

        summary = {
            "initial_rows": len(df),
            "duplicates_removed": 0,
            "missing_removed": 0,
            "invalid_removed": 0,
            "final_rows": 0,
        }

        # -----------------------------------
        # Remove Duplicate Records
        # -----------------------------------

        before = len(df)

        df = df.drop_duplicates()

        summary["duplicates_removed"] = before - len(df)

        # -----------------------------------
        # Remove Missing Values
        # -----------------------------------

        before = len(df)

        df = df.dropna()

        summary["missing_removed"] = before - len(df)

        # -----------------------------------
        # Convert Numeric Columns
        # -----------------------------------

        for column in NUMERIC_COLUMNS:

            df[column] = pd.to_numeric(
                df[column],
                errors="coerce",
            )

        before = len(df)

        df = df.dropna()

        summary["invalid_removed"] += before - len(df)

        # -----------------------------------
        # Keep Metrics Between 0 and 1
        # -----------------------------------

        for column in NUMERIC_COLUMNS:

            df = df[
                (df[column] >= 0)
                & (df[column] <= 1)
            ]

        summary["final_rows"] = len(df)

        logger.info(
            "Cleaning completed | Initial=%d Final=%d",
            summary["initial_rows"],
            summary["final_rows"],
        )

        return df.reset_index(drop=True), summary

    except Exception as e:

        logger.exception(f"Data cleaning failed: {e}")

        raise