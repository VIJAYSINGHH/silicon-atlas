"""Automated tests for data cleaning utilities."""

import pandas as pd
import pytest

from silicon_atlas.processing.data_cleaner import clean_data


def test_column_standardization():
    data = pd.DataFrame({" Country Name ": ["India"]})
    result = clean_data(data)

    assert list(result.columns) == ["country_name"]


def test_remove_duplicates():
    data = pd.DataFrame({"country": ["India", "India", "Japan"]})
    result = clean_data(data)

    assert len(result) == 2


def test_remove_empty_rows():
    data = pd.DataFrame({"country": ["India", None, " "]})
    result = clean_data(data)

    assert len(result) == 1


def test_preserve_partial_missing_values():
    data = pd.DataFrame({"country": ["India"], "value": [None]})
    result = clean_data(data)

    assert len(result) == 1
    assert pd.isna(result.iloc[0]["value"])


def test_preserve_original_data():
    data = pd.DataFrame({" Country ": ["India", "India"]})
    original = data.copy(deep=True)

    clean_data(data)

    pd.testing.assert_frame_equal(data, original)


def test_duplicate_column_names():
    data = pd.DataFrame({"Country": ["India"], "country": ["India"]})

    with pytest.raises(ValueError):
        clean_data(data)
