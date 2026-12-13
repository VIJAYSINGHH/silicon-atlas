"""Country-level market intelligence for SILICON ATLAS."""

import logging
import math

import pandas as pd

logger = logging.getLogger(__name__)


def analyze_country_market(
    data: pd.DataFrame,
    country_column: str = "country",
    value_column: str = "value",
) -> pd.DataFrame:
    """Calculate country-level market values, shares and rankings."""

    if data.empty:
        raise ValueError("Dataset is empty.")

    if data.columns.duplicated().any():
        raise ValueError("Duplicate column names detected.")

    if country_column == value_column:
        raise ValueError("Country and value columns must differ.")

    required = {country_column, value_column}
    missing = required - set(data.columns)

    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")

    working = data[[country_column, value_column]].copy()
    working.columns = ["country", "market_value"]

    if working["country"].isna().any():
        raise ValueError("Missing country names detected.")

    working["country"] = (
        working["country"].astype(str).str.strip()
    )

    if working["country"].eq("").any():
        raise ValueError("Empty country names detected.")

    working["market_value"] = pd.to_numeric(
        working["market_value"],
        errors="raise",
    )

    values = working["market_value"]

    if values.isna().any():
        raise ValueError("Missing market values detected.")

    if not values.map(math.isfinite).all():
        raise ValueError("Infinite market values detected.")

    if values.lt(0).any():
        raise ValueError("Negative market values are not supported.")

    result = (
        working.groupby("country", as_index=False)
        .agg(
            market_value=("market_value", "sum"),
            record_count=("market_value", "size"),
        )
        .sort_values(
            ["market_value", "country"],
            ascending=[False, True],
        )
        .reset_index(drop=True)
    )

    total = float(result["market_value"].sum())

    if not math.isfinite(total) or total <= 0:
        raise ValueError("Total market value must be positive and finite.")

    result["market_share_pct"] = (
        result["market_value"] / total * 100
    )

    result["rank"] = (
        result["market_value"]
        .rank(method="min", ascending=False)
        .astype(int)
    )

    logger.info(
        "Country intelligence completed for %d countries.",
        len(result),
    )

    return result
