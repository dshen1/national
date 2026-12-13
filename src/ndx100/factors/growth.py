import pandas as pd

REQUIRED_COLS = ["rev_growth_1y", "rev_growth_3y", "eps_growth_1y", "eps_growth_3y", "rev_growth_qoq"]


def growth_features(fundamentals: pd.DataFrame) -> pd.DataFrame:
    df = fundamentals.set_index("ticker").copy()
    for col in REQUIRED_COLS:
        if col not in df.columns:
            df[col] = float("nan")
    return df[REQUIRED_COLS].reset_index()
