import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.ndx100.pipeline import refresh_daily


def main() -> None:
    parser = argparse.ArgumentParser(description="Refresh NDX100 market data")
    parser.add_argument("--tickers", nargs="*", default=None, help="subset of tickers")
    args = parser.parse_args()
    result = refresh_daily(tickers=args.tickers)
    print(f"refreshed {len(result['bars'])} tickers as of {result['asof']}")
    total_signals = sum(len(v) for v in result["signals"].values())
    print(f"signals: {total_signals}")


if __name__ == "__main__":
    main()
