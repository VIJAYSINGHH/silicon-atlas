"""Data cleaning utilities for SILICON ATLAS."""

import pandas as pd


def clean_data(data: pd.DataFrame) -> pd.DataFrame:
    """Clean and standardize a dataset."""
    cleaned = data.copy()

    cleaned.columns = (
        cleaned.columns.astype(str)
        .str.strip()
        .str.lower()
        .str.replace(r"\s+", "_", regex=True)
    )

    if cleaned.columns.duplicated().any():
        raise ValueError("Duplicate column names detected.")

    cleaned = cleaned.replace(r"^\s*$", pd.NA, regex=True)

    cleaned = cleaned.dropna(how="all")
    cleaned = cleaned.drop_duplicates()

    return cleaned.reset_index(drop=True)
