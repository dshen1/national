import numpy as np
import pandas as pd

DEFAULT_WEIGHTS = {
    "quality": 0.30,
    "valuation": 0.25,
    "momentum": 0.20,
    "ownership_flow": 0.15,
    "liquidity": 0.10,
}


def zscore(s: pd.Series, invert: bool = False) -> pd.Series:
    std = s.std()
    if not std or np.isnan(std):
        return pd.Series(0.0, index=s.index)
    z = (s - s.mean()) / std
    return -z if invert else z


def composite_score(
    features: pd.DataFrame,
    weights: dict[str, float] | None = None,
) -> pd.DataFrame:
    weights = weights or DEFAULT_WEIGHTS
    df = features.set_index("ticker").copy()
    parts = {}

    if {"roe", "net_margin", "debt_to_equity"} <= set(df.columns):
        q = (
            zscore(df["roe"].fillna(df["roe"].median()))
            + zscore(df["net_margin"].fillna(df["net_margin"].median()))
            - zscore(df["debt_to_equity"].fillna(df["debt_to_equity"].median()))
        ) / 3
        parts["quality"] = q

    if "pe_ttm" in df.columns:
        parts["valuation"] = zscore(df["pe_ttm"], invert=True)

    if "mom_20d" in df.columns:
        parts["momentum"] = zscore(df["mom_20d"])

    if "nb_flow_z" in df.columns:
        parts["ownership_flow"] = zscore(df["nb_flow_z"])

    if "adv20" in df.columns:
        parts["liquidity"] = zscore(df["adv20"])

    score = pd.Series(0.0, index=df.index)
    total_w = 0.0
    for key, w in weights.items():
        if key in parts:
            score = score + w * parts[key].fillna(0)
            total_w += w
    if total_w:
        score = score / total_w

    out = df.reset_index()[["ticker"]]
    out["composite"] = score.values
    out["rank"] = out["composite"].rank(ascending=False, method="first").astype(int)
    n = len(out)
    bins = sorted({0, int(np.ceil(n * 0.2)), int(np.ceil(n * 0.5)), n})
    labels = ["A", "B", "C", "D"][: len(bins) - 1]
    out["tier"] = pd.cut(out["rank"], bins=bins, labels=labels, include_lowest=True)
    return out.sort_values("rank")
