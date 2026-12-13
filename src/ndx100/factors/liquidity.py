import pandas as pd


def liquidity_features(bars_by_ticker: dict[str, pd.DataFrame], window: int = 20) -> pd.DataFrame:
    rows = []
    for ticker, df in bars_by_ticker.items():
        tail = df.tail(window)
        rows.append(
            {
                "ticker": ticker,
                "adv20": tail["amount"].mean() if "amount" in tail else float("nan"),
                "volume20": tail["volume"].mean(),
                "turnover_proxy": tail["amount"].mean() / tail["close"].mean() if len(tail) else float("nan"),
            }
        )
    return pd.DataFrame(rows)
