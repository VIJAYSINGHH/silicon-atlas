"""Automated tests for country-level market intelligence."""

import pandas as pd
import pytest

from silicon_atlas.analytics.country_intelligence import analyze_country_market


def test_country_aggregation():
    data = pd.DataFrame({
        "country": ["India", "USA", "India"],
        "value": [100, 300, 200],
    })

    result = analyze_country_market(data)

    assert len(result) == 2
    assert result["market_value"].tolist() == [300, 300]
    assert result["record_count"].tolist() == [2, 1]


def test_market_share():
    data = pd.DataFrame({
        "country": ["India", "USA"],
        "value": [200, 800],
    })

    result = analyze_country_market(data)

    assert result["market_share_pct"].tolist() == [80, 20]
    assert result["market_share_pct"].sum() == pytest.approx(100)


def test_country_ranking():
    data = pd.DataFrame({
        "country": ["India", "USA", "Japan"],
        "value": [100, 500, 300],
    })

    result = analyze_country_market(data)

    assert result["country"].tolist() == ["USA", "Japan", "India"]
    assert result["rank"].tolist() == [1, 2, 3]


def test_equal_rankings():
    data = pd.DataFrame({
        "country": ["India", "Japan", "USA"],
        "value": [200, 200, 100],
    })

    result = analyze_country_market(data)

    assert result["rank"].tolist() == [1, 1, 3]


def test_country_whitespace():
    data = pd.DataFrame({
        "country": ["India", " India "],
        "value": [100, 200],
    })

    result = analyze_country_market(data)

    assert len(result) == 1
    assert result.iloc[0]["market_value"] == 300


def test_empty_dataset():
    with pytest.raises(ValueError):
        analyze_country_market(pd.DataFrame())


def test_missing_columns():
    data = pd.DataFrame({"country": ["India"]})

    with pytest.raises(ValueError):
        analyze_country_market(data)


def test_missing_country():
    data = pd.DataFrame({
        "country": [None],
        "value": [100],
    })

    with pytest.raises(ValueError):
        analyze_country_market(data)


def test_negative_market_value():
    data = pd.DataFrame({
        "country": ["India"],
        "value": [-100],
    })

    with pytest.raises(ValueError):
        analyze_country_market(data)


def test_zero_market_total():
    data = pd.DataFrame({
        "country": ["India"],
        "value": [0],
    })

    with pytest.raises(ValueError):
        analyze_country_market(data)


def test_invalid_numeric_value():
    data = pd.DataFrame({
        "country": ["India"],
        "value": ["invalid"],
    })

    with pytest.raises(ValueError):
        analyze_country_market(data)


def test_infinite_market_value():
    data = pd.DataFrame({
        "country": ["India"],
        "value": [float("inf")],
    })

    with pytest.raises(ValueError):
        analyze_country_market(data)


def test_original_data_preserved():
    data = pd.DataFrame({
        "country": [" India "],
        "value": [100],
    })

    original = data.copy(deep=True)

    analyze_country_market(data)

    pd.testing.assert_frame_equal(data, original)
