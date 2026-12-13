import pandas as pd

REQUIRED_COLS = ["roe", "roa", "gross_margin", "net_margin", "debt_to_equity", "fcf", "cash_conversion"]


def quality_features(fundamentals: pd.DataFrame) -> pd.DataFrame:
    df = fundamentals.set_index("ticker").copy()
    for col in REQUIRED_COLS:
        if col not in df.columns:
            df[col] = float("nan")
    return df[REQUIRED_COLS].reset_index()
