"""DeFi narrative + on-chain strategy (v267)."""

from typing import Any, Dict
from src.strategies.base import BaseStrategy


class DeFiNarrativeStrategy(BaseStrategy):
    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        st_dir = market_snapshot.get("supertrend_direction", 0)
        cmo = market_snapshot.get("cmo", 0)
        anomaly = market_snapshot.get("anomaly_score", 0)
        if st_dir == 1 and cmo > 20 and anomaly < 0.15:
            return {
                "action": "buy",
                "confidence": 0.5,
                "size_hint": 0.008,
                "rationale": "DeFi Supertrend + CMO confirmation (TVL proxy stub).",
                "metadata": {"version": "v267"},
            }
        return {
            "action": "hold",
            "confidence": 0.0,
            "size_hint": 0.0,
            "rationale": "DeFi strategy — incorporate TVL proxy + Supertrend/CMO/BBW.",
            "metadata": {"version": "v267"},
        }
