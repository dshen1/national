# NDX100 Screener Dashboard

A single-universe screener dashboard for a curated list of ~93 Chinese A-share
holdings (plus 6 index ETFs), with an emphasis on Central Huijin / QFII / ADIA
ownership signals.

## Layout

- `config/universe.py` — deduplicated NDX100 ticker list with sector and ownership tags
- `src/ndx100/data/` — market-data fetching (akshare) and SQLite storage
- `src/ndx100/factors/` — valuation, quality, growth, technical, liquidity, ownership factors
- `src/ndx100/scoring.py` — cross-sectional z-score composite ranking
- `src/ndx100/signals.py` — discrete alert flags (Huijin增持, northbound flow, crosses, ...)
- `src/ndx100/pipeline.py` — daily refresh orchestration
- `app/dashboard.py` — Streamlit dashboard
- `scripts/refresh.py` — CLI entry point for the daily data refresh
- `tests/` — unit tests

## Usage

```bash
pip install -r requirements.txt
python scripts/refresh.py            # pull latest daily bars + quotes
streamlit run app/dashboard.py        # open the dashboard
pytest tests/ -q
```

Data is stored in `data/ndx100.db` (SQLite). Prices refresh daily after market
close; filing-driven data (fundamentals, Huijin/QFII holdings) refreshes on
disclosure dates.
