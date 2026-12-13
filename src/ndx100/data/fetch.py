import datetime as dt

import pandas as pd


def _to_akshare_symbol(ticker: str) -> str:
    code, exchange = ticker.split(".")
    prefix = "sh" if exchange == "SS" else "sz"
    return f"{prefix}{code}"


def fetch_daily_bars(ticker: str, start: str | None = None, end: str | None = None) -> pd.DataFrame:
    import akshare as ak

    end = end or dt.date.today().isoformat()
    start = start or (dt.date.today() - dt.timedelta(days=800)).isoformat()
    start = start.replace("-", "")
    end = end.replace("-", "")
    df = ak.stock_zh_a_hist(
        symbol=_to_akshare_symbol(ticker), period="daily",
        start_date=start, end_date=end, adjust="qfq",
    )
    df = df.rename(
        columns={
            "日期": "date", "开盘": "open", "最高": "high",
            "最低": "low", "收盘": "close", "成交量": "volume", "成交额": "amount",
        }
    )
    df["ticker"] = ticker
    df["date"] = pd.to_datetime(df["date"]).dt.strftime("%Y-%m-%d")
    return df[["ticker", "date", "open", "high", "low", "close", "volume", "amount"]]


def fetch_quote_snapshot(ticker: str) -> dict:
    import akshare as ak

    spot = ak.stock_zh_a_spot_em()
    code = ticker.split(".")[0]
    row = spot[spot["代码"] == code]
    if row.empty:
        return {"ticker": ticker, "asof": dt.date.today().isoformat()}
    r = row.iloc[0]
    return {
        "ticker": ticker,
        "asof": dt.date.today().isoformat(),
        "pe_ttm": _safe_float(r.get("市盈率-动态")),
        "pb": _safe_float(r.get("市净率")),
        "ps": _safe_float(r.get("市销率")),
        "dividend_yield": _safe_float(r.get("股息率")),
        "total_mv": _safe_float(r.get("总市值")),
        "float_mv": _safe_float(r.get("流通市值")),
    }


def fetch_northbound_flow(days: int = 20) -> pd.DataFrame:
    import akshare as ak

    df = ak.stock_hsgt_fund_flow_summary_em()
    return df.tail(days)


def _safe_float(v) -> float | None:
    try:
        return float(v)
    except (TypeError, ValueError):
        return None
