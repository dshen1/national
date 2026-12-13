import numpy as np
import pandas as pd


def valuation_snapshot(quotes: pd.DataFrame) -> pd.DataFrame:
    df = quotes.set_index("ticker").copy()
    for col in ("pe_ttm", "pb", "ps", "dividend_yield"):
        if col in df:
            df[f"{col}_pctile"] = df[col].rank(pct=True)
    return df.reset_index()


def sector_relative(df: pd.DataFrame, sector_map: dict[str, str], metric: str = "pe_ttm") -> pd.Series:
    out = {}
    for sector, grp in df.groupby(df["ticker"].map(sector_map)):
        med = grp[metric].median()
        for t, v in grp.set_index("ticker")[metric].items():
            out[t] = (v - med) / med if med else np.nan
    return pd.Series(out, name=f"{metric}_vs_sector")
