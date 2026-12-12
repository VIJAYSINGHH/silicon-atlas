"""Automated tests for SQLite database storage."""

import pandas as pd
import pytest

from silicon_atlas.storage.sqlite_storage import (
    load_dataset,
    save_dataset,
)


def test_database_creation(tmp_path):
    path = tmp_path / "atlas.db"
    data = pd.DataFrame({"country": ["India"]})

    assert save_dataset(data, path, "countries") == 1
    assert path.is_file()


def test_save_and_load_dataset(tmp_path):
    path = tmp_path / "atlas.db"
    data = pd.DataFrame({
        "country": ["India", "Japan"],
        "value": [100, 200],
    })

    save_dataset(data, path, "semiconductors")
    result = load_dataset(path, "semiconductors")

    pd.testing.assert_frame_equal(result, data)


def test_append_records(tmp_path):
    path = tmp_path / "atlas.db"

    first = pd.DataFrame({"country": ["India"]})
    second = pd.DataFrame({"country": ["Japan"]})

    save_dataset(first, path, "countries")
    save_dataset(second, path, "countries")

    result = load_dataset(path, "countries")

    assert len(result) == 2
    assert set(result["country"]) == {"India", "Japan"}


def test_reject_empty_dataset(tmp_path):
    path = tmp_path / "atlas.db"

    with pytest.raises(ValueError, match="empty dataset"):
        save_dataset(pd.DataFrame(), path, "countries")


def test_reject_invalid_table_name(tmp_path):
    path = tmp_path / "atlas.db"
    data = pd.DataFrame({"country": ["India"]})

    with pytest.raises(ValueError, match="Invalid table name"):
        save_dataset(data, path, "invalid-table;")

    with pytest.raises(ValueError, match="Invalid table name"):
        load_dataset(path, "invalid-table;")


def test_missing_database(tmp_path):
    path = tmp_path / "missing.db"

    with pytest.raises(FileNotFoundError):
        load_dataset(path, "countries")
