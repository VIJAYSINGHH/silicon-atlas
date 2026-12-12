"""Integration tests for the SILICON ATLAS data pipeline."""

import pytest

from silicon_atlas.pipeline.data_pipeline import run_pipeline


def test_successful_pipeline(tmp_path):
    path = tmp_path / "data.csv"
    path.write_text(
        "country,value\nIndia,100\nJapan,200\n",
        encoding="utf-8",
    )

    result = run_pipeline(path, ["country", "value"], ["value"])

    assert len(result) == 2
    assert list(result.columns) == ["country", "value"]
    assert result["value"].sum() == 300


def test_pipeline_column_cleaning(tmp_path):
    path = tmp_path / "data.csv"
    path.write_text(
        " Country Name , Value \nIndia,100\n",
        encoding="utf-8",
    )

    result = run_pipeline(path, ["country_name", "value"])

    assert list(result.columns) == ["country_name", "value"]


def test_pipeline_removes_duplicates(tmp_path):
    path = tmp_path / "data.csv"
    path.write_text(
        "country,value\nIndia,100\nIndia,100\n",
        encoding="utf-8",
    )

    result = run_pipeline(path, ["country", "value"])

    assert len(result) == 1


def test_pipeline_rejects_invalid_data(tmp_path):
    path = tmp_path / "data.csv"
    path.write_text(
        "country,value\nIndia,invalid\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="Invalid numeric type"):
        run_pipeline(path, ["country", "value"], ["value"])


def test_pipeline_missing_file(tmp_path):
    path = tmp_path / "missing.csv"

    with pytest.raises(FileNotFoundError):
        run_pipeline(path, ["country"])
