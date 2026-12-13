"""Statistical analytics engine for SILICON ATLAS."""

import logging
import math

import pandas as pd

logger = logging.getLogger(__name__)


def calculate_statistics(
    data: pd.DataFrame,
    column: str,
) -> dict[str, int | float]:
    """Calculate descriptive statistics for a numeric column."""

    if data.empty:
        raise ValueError("Dataset is empty.")

    if column not in data.columns:
        raise ValueError(f"Column not found: {column}")

    values = pd.to_numeric(
        data[column],
        errors="raise",
    ).dropna()

    if values.empty:
        raise ValueError("No valid numeric values found.")

    if not values.map(math.isfinite).all():
        raise ValueError("Infinite values are not supported.")

    statistics = {
        "count": int(values.count()),
        "missing_count": int(data[column].isna().sum()),
        "total": float(values.sum()),
        "mean": float(values.mean()),
        "median": float(values.median()),
        "minimum": float(values.min()),
        "maximum": float(values.max()),
        "standard_deviation": float(values.std(ddof=0)),
        "variance": float(values.var(ddof=0)),
        "range": float(values.max() - values.min()),
        "q1": float(values.quantile(0.25)),
        "q3": float(values.quantile(0.75)),
    }

    logger.info("Statistical analysis completed for %s.", column)

    return statistics
