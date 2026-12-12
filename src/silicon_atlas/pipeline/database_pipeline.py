"""Integrated database pipeline for SILICON ATLAS."""

import logging
from pathlib import Path

from silicon_atlas.pipeline.data_pipeline import run_pipeline
from silicon_atlas.storage.sqlite_storage import save_dataset

logger = logging.getLogger(__name__)


def run_database_pipeline(
    file_path: str | Path,
    database_path: str | Path,
    table_name: str,
    required_columns: list[str],
    numeric_columns: list[str] | None = None,
) -> int:
    """Process, validate, and store a dataset."""

    logger.info("Starting database pipeline.")

    data = run_pipeline(
        file_path,
        required_columns,
        numeric_columns,
    )

    records = save_dataset(
        data,
        database_path,
        table_name,
    )

    logger.info(
        "Database pipeline completed: %d records stored.",
        records,
    )

    return records
