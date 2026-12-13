import numpy as np
import pandas as pd

from src.ndx100.factors import technical
from src.ndx100 import scoring


def _bars(n=120):
    dates = pd.date_range("2024-01-01", periods=n, freq="B").strftime("%Y-%m-%d")
    close = pd.Series(np.linspace(10, 20, n) + np.sin(np.arange(n) / 5))
    return pd.DataFrame(
        {
            "ticker": "000001.SZ",
            "date": dates,
            "open": close, "high": close * 1.01, "low": close * 0.99,
            "close": close, "volume": np.full(n, 1e6), "amount": np.full(n, 1e8),
        }
    )


def test_moving_averages():
    df = technical.add_moving_averages(_bars())
    assert "ma20" in df and "ma60" in df and "ma120" in df
    assert not df["ma20"].dropna().empty


def test_rsi_bounds():
    r = technical.rsi(_bars()["close"]).dropna()
    assert ((r >= 0) & (r <= 100)).all()


def test_composite_score_ranks():
    feats = pd.DataFrame(
        {
            "ticker": ["a", "b", "c"],
            "pe_ttm": [10.0, 30.0, 20.0],
            "mom_20d": [0.2, -0.1, 0.05],
            "adv20": [1e9, 1e8, 5e8],
        }
    )
    out = scoring.composite_score(feats)
    assert list(out["rank"]) == [1, 2, 3]
    assert set(out["tier"]) <= {"A", "B", "C"}
