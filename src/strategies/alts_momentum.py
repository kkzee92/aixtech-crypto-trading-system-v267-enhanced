"""Alts momentum strategy (v267)."""

from typing import Any, Dict
from src.strategies.base import BaseStrategy


class AltsMomentumStrategy(BaseStrategy):
    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        st_dir = market_snapshot.get("supertrend_direction", 0)
        bbw = market_snapshot.get("bb_width", 0.05)
        liq = market_snapshot.get("liquidity_usd", 0)
        if st_dir == 1 and bbw > 0.03 and liq > 500_000:
            return {
                "action": "buy",
                "confidence": 0.55,
                "size_hint": 0.01,
                "rationale": "Alts Supertrend confirmation + BBW expansion + liquidity.",
                "metadata": {"version": "v267"},
            }
        return {
            "action": "hold",
            "confidence": 0.0,
            "size_hint": 0.0,
            "rationale": "Alts strategy — add liquidity ranking + Supertrend/BBW/CMO.",
            "metadata": {"version": "v267"},
        }
