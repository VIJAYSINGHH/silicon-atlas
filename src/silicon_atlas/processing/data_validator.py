"""Data validation utilities for SILICON ATLAS."""

import pandas as pd


def validate_data(
    data: pd.DataFrame,
    required_columns: list[str],
    numeric_columns: list[str] | None = None,
) -> None:
    """Validate dataset structure and required values."""

    if data.empty:
        raise ValueError("Dataset is empty.")

    if data.columns.duplicated().any():
        raise ValueError("Duplicate column names detected.")

    missing = set(required_columns) - set(data.columns)

    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")

    for column in required_columns:
        if data[column].isna().any():
            raise ValueError(f"Missing values in: {column}")

    for column in numeric_columns or []:
        if column not in data.columns:
            raise ValueError(f"Missing numeric column: {column}")

        if not pd.api.types.is_numeric_dtype(data[column]):
            raise ValueError(f"Invalid numeric type: {column}")
