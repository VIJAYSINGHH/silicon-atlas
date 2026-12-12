"""Integrated data pipeline for SILICON ATLAS."""

import logging
from pathlib import Path

import pandas as pd

from silicon_atlas.ingestion.csv_loader import load_csv
from silicon_atlas.processing.data_cleaner import clean_data
from silicon_atlas.processing.data_validator import validate_data

logger = logging.getLogger(__name__)


def run_pipeline(
    file_path: str | Path,
    required_columns: list[str],
    numeric_columns: list[str] | None = None,
) -> pd.DataFrame:
    """Execute the ingestion, cleaning, and validation pipeline."""

    logger.info("Starting SILICON ATLAS data pipeline.")

    data = load_csv(file_path)
    logger.info("Loaded %d records.", len(data))

    cleaned_data = clean_data(data)
    logger.info("Cleaned dataset: %d records.", len(cleaned_data))

    validate_data(
        cleaned_data,
        required_columns,
        numeric_columns,
    )

    logger.info("Dataset validation successful.")
    logger.info("Data pipeline completed successfully.")

    return cleaned_data
