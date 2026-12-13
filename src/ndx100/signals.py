from .data.store import log_signal
from .factors import technical


def evaluate_ticker(ticker: str, bars) -> list[tuple[str, str]]:
    df = technical.add_moving_averages(bars)
    found = []
    asof = df["date"].iloc[-1]
    for s in technical.detect_crosses(df):
        found.append((s, f"cross detected as of {asof}"))
    if len(df) >= 60:
        if df["close"].iloc[-1] > df["ma60"].iloc[-1]:
            found.append(("ABOVE_MA60", f"close {df['close'].iloc[-1]:.2f} > MA60"))
        else:
            found.append(("BELOW_MA60", f"close {df['close'].iloc[-1]:.2f} < MA60"))
    p52 = technical.pct_from_52w_high(df)
    if p52 < -0.30:
        found.append(("DRAWDOWN_52W_GT30PCT", f"{p52:.1%} from 52w high"))
    vz = technical.volume_zscore(df)
    if vz == vz and vz > 2.5:
        found.append(("VOLUME_SPIKE", f"volume z-score {vz:.2f}"))
    return found


def evaluate_universe(bars_by_ticker: dict, log: bool = True) -> dict[str, list[str]]:
    result = {}
    for ticker, bars in bars_by_ticker.items():
        flags = []
        for signal, detail in evaluate_ticker(ticker, bars):
            flags.append(signal)
            if log:
                log_signal(ticker, signal, bars["date"].iloc[-1], detail)
        result[ticker] = flags
    return result
