"""Automated tests for the statistical analytics engine."""

import pandas as pd
import pytest

from silicon_atlas.analytics.statistical_engine import calculate_statistics


def test_basic_statistics():
    data = pd.DataFrame({"value": [10, 20, 30, 40, 50]})
    result = calculate_statistics(data, "value")

    assert result["count"] == 5
    assert result["total"] == 150
    assert result["mean"] == 30
    assert result["median"] == 30
    assert result["minimum"] == 10
    assert result["maximum"] == 50
    assert result["range"] == 40
    assert result["variance"] == 200
    assert result["standard_deviation"] == pytest.approx(200**0.5)
    assert result["q1"] == 20
    assert result["q3"] == 40


def test_missing_values():
    data = pd.DataFrame({"value": [10, None, 30]})
    result = calculate_statistics(data, "value")

    assert result["count"] == 2
    assert result["missing_count"] == 1
    assert result["mean"] == 20


def test_empty_dataset():
    with pytest.raises(ValueError):
        calculate_statistics(pd.DataFrame(), "value")


def test_missing_column():
    data = pd.DataFrame({"value": [100]})

    with pytest.raises(ValueError):
        calculate_statistics(data, "market")


def test_invalid_numeric_data():
    data = pd.DataFrame({"value": ["invalid"]})

    with pytest.raises(ValueError):
        calculate_statistics(data, "value")


def test_all_missing_values():
    data = pd.DataFrame({"value": [None, None]})

    with pytest.raises(ValueError):
        calculate_statistics(data, "value")


def test_infinite_values():
    data = pd.DataFrame({"value": [10, float("inf")]})

    with pytest.raises(ValueError):
        calculate_statistics(data, "value")


def test_single_value():
    data = pd.DataFrame({"value": [100]})
    result = calculate_statistics(data, "value")

    assert result["mean"] == 100
    assert result["variance"] == 0
    assert result["standard_deviation"] == 0
    assert result["range"] == 0
