import sys
from pathlib import Path

import pandas as pd
import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from config.universe import NDX100
from src.ndx100.data import store
from src.ndx100 import pipeline, signals

st.set_page_config(page_title="NDX100 Screener", layout="wide")
st.title("NDX100 Screener Dashboard")

store.init_db()
bars_by_ticker = {h.ticker: store.load_bars(h.ticker) for h in NDX100}
bars_by_ticker = {t: df for t, df in bars_by_ticker.items() if not df.empty}

sig = signals.evaluate_universe(bars_by_ticker, log=False)
sig_df = pd.DataFrame(
    [(t, s) for t, flags in sig.items() for s in flags], columns=["ticker", "signal"]
)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Holdings with data", len(bars_by_ticker))
col2.metric("Active signals", len(sig_df))
col3.metric("Universe size", len(NDX100))
col4.metric("Last refresh", max((df["date"].iloc[-1] for df in bars_by_ticker.values()), default="n/a"))

tab_screener, tab_signals, tab_sector = st.tabs(["Screener", "Signals", "Sector rollup"])

with tab_screener:
    rows = []
    for h in NDX100:
        df = bars_by_ticker.get(h.ticker)
        if df is None:
            continue
        d = df
        rows.append(
            {
                "ticker": h.ticker, "name": h.name, "sector": h.sector,
                "tags": ",".join(h.tags), "close": d["close"].iloc[-1],
                "mom_20d": d["close"].iloc[-1] / d["close"].iloc[-21] - 1 if len(d) > 20 else None,
                "signals": ",".join(sig.get(h.ticker, [])),
            }
        )
    st.dataframe(pd.DataFrame(rows), use_container_width=True)

with tab_signals:
    st.dataframe(sig_df.sort_values("ticker"), use_container_width=True)

with tab_sector:
    df = pd.DataFrame(
        {
            "ticker": h.ticker,
            "sector": h.sector,
            "close": bars_by_ticker[h.ticker]["close"].iloc[-1],
        }
        for h in NDX100 if h.ticker in bars_by_ticker
    )
    rollup = df.groupby("sector").agg(holdings=("ticker", "count"), median_close=("close", "median"))
    st.dataframe(rollup, use_container_width=True)
