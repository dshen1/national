import sqlite3
from pathlib import Path

import pandas as pd

DB_PATH = Path(__file__).resolve().parents[3] / "data" / "ndx100.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS daily_bars (
    ticker TEXT NOT NULL,
    date TEXT NOT NULL,
    open REAL, high REAL, low REAL, close REAL,
    volume REAL, amount REAL,
    PRIMARY KEY (ticker, date)
);
CREATE TABLE IF NOT EXISTS quotes (
    ticker TEXT PRIMARY KEY,
    asof TEXT, pe_ttm REAL, pb REAL, ps REAL,
    dividend_yield REAL, total_mv REAL, float_mv REAL
);
CREATE TABLE IF NOT EXISTS signals (
    ticker TEXT NOT NULL,
    signal TEXT NOT NULL,
    asof TEXT NOT NULL,
    detail TEXT,
    PRIMARY KEY (ticker, signal, asof)
);
"""


def get_conn(db_path: Path = DB_PATH) -> sqlite3.Connection:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA journal_mode=WAL")
    return conn


def init_db(db_path: Path = DB_PATH) -> None:
    with get_conn(db_path) as conn:
        conn.executescript(SCHEMA)


def upsert_bars(df: pd.DataFrame, db_path: Path = DB_PATH) -> None:
    if df.empty:
        return
    with get_conn(db_path) as conn:
        conn.executemany(
            "INSERT OR REPLACE INTO daily_bars (ticker, date, open, high, low, close, volume, amount) "
            "VALUES (:ticker, :date, :open, :high, :low, :close, :volume, :amount)",
            df.to_dict("records"),
        )


def load_bars(ticker: str, db_path: Path = DB_PATH) -> pd.DataFrame:
    with get_conn(db_path) as conn:
        return pd.read_sql_query(
            "SELECT * FROM daily_bars WHERE ticker = ? ORDER BY date", conn, params=(ticker,)
        )


def upsert_quote(row: dict, db_path: Path = DB_PATH) -> None:
    cols = ", ".join(row.keys())
    placeholders = ", ".join(f":{k}" for k in row)
    with get_conn(db_path) as conn:
        conn.execute(
            f"INSERT OR REPLACE INTO quotes ({cols}) VALUES ({placeholders})", row
        )


def log_signal(ticker: str, signal: str, asof: str, detail: str = "", db_path: Path = DB_PATH) -> None:
    with get_conn(db_path) as conn:
        conn.execute(
            "INSERT OR IGNORE INTO signals (ticker, signal, asof, detail) VALUES (?, ?, ?, ?)",
            (ticker, signal, asof, detail),
        )


def load_signals(db_path: Path = DB_PATH) -> pd.DataFrame:
    with get_conn(db_path) as conn:
        return pd.read_sql_query("SELECT * FROM signals ORDER BY asof DESC", conn)
