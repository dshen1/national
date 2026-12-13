import numpy as np
import pandas as pd


def add_moving_averages(df: pd.DataFrame, windows=(20, 60, 120)) -> pd.DataFrame:
    out = df.copy()
    for w in windows:
        out[f"ma{w}"] = out["close"].rolling(w).mean()
    return out


def rsi(close: pd.Series, period: int = 14) -> pd.Series:
    delta = close.diff()
    gain = delta.clip(lower=0).ewm(alpha=1 / period, adjust=False).mean()
    loss = (-delta.clip(upper=0)).ewm(alpha=1 / period, adjust=False).mean()
    rs = gain / loss.replace(0, np.nan)
    return 100 - 100 / (1 + rs)


def macd(close: pd.Series, fast: int = 12, slow: int = 26, signal: int = 9) -> pd.DataFrame:
    ema_fast = close.ewm(span=fast, adjust=False).mean()
    ema_slow = close.ewm(span=slow, adjust=False).mean()
    dif = ema_fast - ema_slow
    dea = dif.ewm(span=signal, adjust=False).mean()
    hist = (dif - dea) * 2
    return pd.DataFrame({"macd": dif, "signal": dea, "hist": hist})


def pct_from_52w_high(df: pd.DataFrame) -> float:
    if len(df) < 250:
        window = df["high"]
    else:
        window = df["high"].tail(250)
    high = window.max()
    if not high:
        return np.nan
    return float(df["close"].iloc[-1] / high - 1.0)


def volume_zscore(df: pd.DataFrame, window: int = 20) -> float:
    vol = df["volume"].tail(window)
    if len(vol) < 2 or vol.std() == 0:
        return np.nan
    return float((vol.iloc[-1] - vol.mean()) / vol.std())


def detect_crosses(df: pd.DataFrame) -> list[str]:
    signals = []
    d = df.tail(3)
    if len(d) < 3:
        return signals
    for fast, slow in ((20, 60), (5, 20)):
        f_col, s_col = f"ma{fast}", f"ma{slow}"
        if f_col not in d or s_col not in d:
            continue
        if d[f_col].iloc[-2] <= d[s_col].iloc[-2] and d[f_col].iloc[-1] > d[s_col].iloc[-1]:
            signals.append(f"GOLDEN_CROSS_MA{fast}_{slow}")
        if d[f_col].iloc[-2] >= d[s_col].iloc[-2] and d[f_col].iloc[-1] < d[s_col].iloc[-1]:
            signals.append(f"DEAD_CROSS_MA{fast}_{slow}")
    return signals
