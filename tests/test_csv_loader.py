"""Automated tests for CSV data ingestion."""

import pytest

from silicon_atlas.ingestion.csv_loader import load_csv


def test_valid_csv(tmp_path):
    path = tmp_path / "sample.csv"
    path.write_text("country,value\nIndia,100\n", encoding="utf-8")

    data = load_csv(path)

    assert len(data) == 1
    assert data.iloc[0]["country"] == "India"
    assert data.iloc[0]["value"] == 100


def test_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_csv(tmp_path / "missing.csv")


def test_invalid_format(tmp_path):
    path = tmp_path / "sample.txt"
    path.write_text("sample data", encoding="utf-8")

    with pytest.raises(ValueError):
        load_csv(path)


def test_empty_dataset(tmp_path):
    path = tmp_path / "empty.csv"
    path.write_text("country,value\n", encoding="utf-8")

    with pytest.raises(ValueError):
        load_csv(path)
