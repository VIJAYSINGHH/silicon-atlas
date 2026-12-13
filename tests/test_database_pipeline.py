"""Automated integration tests for the database pipeline."""

import pytest

from silicon_atlas.pipeline.database_pipeline import run_database_pipeline
from silicon_atlas.storage.sqlite_storage import load_dataset


def test_database_pipeline_success(tmp_path):
    source = tmp_path / "sample.csv"
    database = tmp_path / "atlas.db"

    source.write_text(
        "country,value\nIndia,100\nJapan,200\n",
        encoding="utf-8",
    )

    records = run_database_pipeline(
        source, database, "markets",
        ["country", "value"], ["value"],
    )

    assert records == 2
    assert database.exists()

    data = load_dataset(database, "markets")
    assert len(data) == 2
    assert data["value"].sum() == 300


def test_pipeline_removes_duplicates(tmp_path):
    source = tmp_path / "sample.csv"
    database = tmp_path / "atlas.db"

    source.write_text(
        "country,value\nIndia,100\nIndia,100\n",
        encoding="utf-8",
    )

    records = run_database_pipeline(
        source, database, "markets",
        ["country", "value"], ["value"],
    )

    assert records == 1


def test_pipeline_rejects_invalid_data(tmp_path):
    source = tmp_path / "invalid.csv"
    database = tmp_path / "atlas.db"

    source.write_text(
        "country,value\nIndia,invalid\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError):
        run_database_pipeline(
            source, database, "markets",
            ["country", "value"], ["value"],
        )

    assert not database.exists()


def test_pipeline_missing_file(tmp_path):
    database = tmp_path / "atlas.db"

    with pytest.raises(FileNotFoundError):
        run_database_pipeline(
            tmp_path / "missing.csv",
            database,
            "markets",
            ["country", "value"],
        )

    assert not database.exists()
