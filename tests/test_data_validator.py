"""Automated tests for dataset validation."""

import pandas as pd
import pytest

from silicon_atlas.processing.data_validator import validate_data


def test_valid_dataset():
    data = pd.DataFrame({"country": ["India"], "value": [100]})

    assert validate_data(data, ["country", "value"], ["value"]) is None


def test_empty_dataset():
    data = pd.DataFrame()

    with pytest.raises(ValueError, match="Dataset is empty"):
        validate_data(data, ["country"])


def test_missing_required_columns():
    data = pd.DataFrame({"country": ["India"]})

    with pytest.raises(ValueError, match="Missing columns"):
        validate_data(data, ["country", "value"])


def test_missing_required_values():
    data = pd.DataFrame({"country": [None]})

    with pytest.raises(ValueError, match="Missing values"):
        validate_data(data, ["country"])


def test_invalid_numeric_type():
    data = pd.DataFrame({"value": ["invalid"]})

    with pytest.raises(ValueError, match="Invalid numeric type"):
        validate_data(data, ["value"], ["value"])


def test_missing_numeric_column():
    data = pd.DataFrame({"country": ["India"]})

    with pytest.raises(ValueError, match="Missing numeric column"):
        validate_data(data, ["country"], ["value"])


def test_duplicate_column_names():
    data = pd.DataFrame(
        [["India", "Japan"]],
        columns=["country", "country"],
    )

    with pytest.raises(ValueError, match="Duplicate column"):
        validate_data(data, ["country"])
