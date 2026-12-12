"""SQLite database storage engine for SILICON ATLAS."""

import logging
import re
import sqlite3
from contextlib import closing
from pathlib import Path

import pandas as pd

logger = logging.getLogger(__name__)


def validate_table_name(table_name: str) -> None:
    """Reject unsafe SQL table names."""
    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", table_name):
        raise ValueError("Invalid table name.")


def save_dataset(
    data: pd.DataFrame,
    database_path: str | Path,
    table_name: str,
) -> int:
    """Store a dataset in a SQLite database."""

    validate_table_name(table_name)

    if data.empty:
        raise ValueError("Cannot store an empty dataset.")

    path = Path(database_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with closing(sqlite3.connect(path)) as connection:
        with connection:
            data.to_sql(
                table_name,
                connection,
                if_exists="append",
                index=False,
            )

    logger.info("Stored %d records in %s.", len(data), table_name)

    return len(data)


def load_dataset(
    database_path: str | Path,
    table_name: str,
) -> pd.DataFrame:
    """Retrieve a dataset from a SQLite database."""

    validate_table_name(table_name)

    path = Path(database_path)

    if not path.is_file():
        raise FileNotFoundError(f"Database not found: {path}")

    with closing(sqlite3.connect(path)) as connection:
        data = pd.read_sql_query(
            f'SELECT * FROM "{table_name}"',
            connection,
        )

    logger.info("Retrieved %d records.", len(data))

    return data
