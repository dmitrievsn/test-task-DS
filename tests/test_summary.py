import sys
from pathlib import Path

import pandas as pd

sys.path.append(str(Path(__file__).resolve().parents[1]))

from app import DataSummarizer


def test_summary_contains_expected_columns():
    df = pd.DataFrame({
        "num_col": [1, 2, 3, 0],
        "cat_col": ["a", "b", "a", None],
        "bin_col": [0, 1, 0, 1],
    })

    summary = DataSummarizer(df).summarize()

    assert "column_name" in summary.columns
    assert "column_type" in summary.columns
    assert "mean" in summary.columns
    assert "distinct_values" in summary.columns


def test_numeric_column_stats():
    df = pd.DataFrame({
        "num_col": [1, 2, 3, 4]
    })

    summary = DataSummarizer(df).summarize()
    row = summary[summary["column_name"] == "num_col"].iloc[0]

    assert row["column_type"] == "numeric"
    assert row["min"] == 1
    assert row["max"] == 4
    assert row["mean"] == 2.5


def test_categorical_column_type():
    df = pd.DataFrame({
        "cat_col": ["x", "y", "x", "z"]
    })

    summary = DataSummarizer(df).summarize()
    row = summary[summary["column_name"] == "cat_col"].iloc[0]

    assert row["column_type"] == "categorical"
    assert row["distinct_values"] == 3