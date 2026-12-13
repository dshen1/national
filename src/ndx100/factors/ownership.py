import pandas as pd

from config.universe import NDX100


def ownership_tags() -> pd.DataFrame:
    return pd.DataFrame(
        [
            {"ticker": h.ticker, "name": h.name, "tags": ",".join(h.tags), "note": h.note}
            for h in NDX100
        ]
    )


def northbound_exposure(northbound: pd.DataFrame, window: int = 20) -> dict:
    if northbound.empty or "净流入" not in northbound.columns:
        return {"nb_net_5d": None, "nb_net_20d": None}
    flows = pd.to_numeric(northbound["净流入"], errors="coerce").tail(window)
    return {
        "nb_net_5d": float(flows.tail(5).sum()),
        "nb_net_20d": float(flows.sum()),
    }
