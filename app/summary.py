import pandas as pd
from pandas.api.types import (
    is_bool_dtype,
    is_datetime64_any_dtype,
    is_numeric_dtype,
)


class DataSummarizer:
    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()

    def summarize(self) -> pd.DataFrame:
        rows = []

        for column in self.df.columns:
            rows.append(self._summarize_column(column))

        return pd.DataFrame(rows)

    def _summarize_column(self, column: str) -> dict:
        s = self.df[column]
        clean = s.dropna()

        result = {
            "column_name": column,
            "column_type": self._get_column_type(s),
            "row_count": len(s),
            "missing_count": int(s.isna().sum()),
            "missing_percent": round(s.isna().mean() * 100, 2),
            "distinct_values": int(s.nunique(dropna=True)),
            "min": None,
            "max": None,
            "mean": None,
            "median": None,
            "mode": self._get_mode(s),
            "zero_percent": None,
            "variance": None,
            "std_dev": None,
            "iqr": None,
            "coef_variation": None,
        }

        col_type = result["column_type"]

        if col_type in {"numeric", "binary"}:
            numeric = pd.to_numeric(s, errors="coerce").dropna()

            if not numeric.empty:
                q1 = numeric.quantile(0.25)
                q3 = numeric.quantile(0.75)
                mean_value = numeric.mean()
                std_value = numeric.std()

                result["min"] = self._clean(numeric.min())
                result["max"] = self._clean(numeric.max())
                result["mean"] = self._clean(mean_value)
                result["median"] = self._clean(numeric.median())
                result["zero_percent"] = round((numeric == 0).mean() * 100, 2)
                result["variance"] = self._clean(numeric.var())
                result["std_dev"] = self._clean(std_value)
                result["iqr"] = self._clean(q3 - q1)

                if mean_value != 0:
                    result["coef_variation"] = self._clean(std_value / mean_value)

        elif col_type == "datetime" and not clean.empty:
            result["min"] = str(clean.min())
            result["max"] = str(clean.max())

        return result

    def _get_column_type(self, s: pd.Series) -> str:
        non_null = s.dropna()

        if is_datetime64_any_dtype(s):
            return "datetime"

        if is_bool_dtype(s):
            return "binary"

        if is_numeric_dtype(s):
            if non_null.nunique() == 2:
                return "binary"
            return "numeric"

        if non_null.nunique() == 2:
            return "binary"

        return "categorical"

    def _get_mode(self, s: pd.Series):
        mode = s.mode(dropna=True)
        if mode.empty:
            return None
        return self._clean(mode.iloc[0])

    def _clean(self, value):
        if pd.isna(value):
            return None

        if isinstance(value, pd.Timestamp):
            return str(value)

        if hasattr(value, "item"):
            try:
                value = value.item()
            except Exception:
                pass

        if isinstance(value, float):
            return round(value, 4)

        return value