import datetime as dt
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from config.universe import NDX100
from .data import fetch, store
from .factors import liquidity, technical
from . import signals, scoring


def refresh_daily(tickers: list[str] | None = None, db_path: Path = store.DB_PATH) -> dict:
    store.init_db(db_path)
    tickers = tickers or [h.ticker for h in NDX100]
    bars_by_ticker = {}
    for t in tickers:
        try:
            df = fetch.fetch_daily_bars(t)
            store.upsert_bars(df, db_path)
            bars_by_ticker[t] = store.load_bars(t, db_path)
            store.upsert_quote(fetch.fetch_quote_snapshot(t), db_path)
        except Exception as exc:
            print(f"[warn] {t}: {exc}", file=sys.stderr)
    sig = signals.evaluate_universe(bars_by_ticker, log=True)
    return {"bars": bars_by_ticker, "signals": sig, "asof": dt.date.today().isoformat()}


def build_feature_table(bars_by_ticker: dict, quotes) -> "object":
    import pandas as pd

    rows = []
    for ticker, df in bars_by_ticker.items():
        d = technical.add_moving_averages(df)
        rows.append(
            {
                "ticker": ticker,
                "close": d["close"].iloc[-1],
                "mom_20d": d["close"].iloc[-1] / d["close"].iloc[-21] - 1 if len(d) > 20 else None,
                "pct_from_52w_high": technical.pct_from_52w_high(d),
                "rsi14": technical.rsi(d["close"]).iloc[-1],
            }
        )
    tech = pd.DataFrame(rows)
    liq = liquidity.liquidity_features(bars_by_ticker)
    merged = tech.merge(liq, on="ticker", how="left")
    if quotes is not None:
        merged = merged.merge(quotes, on="ticker", how="left")
    return scoring.composite_score(merged)
