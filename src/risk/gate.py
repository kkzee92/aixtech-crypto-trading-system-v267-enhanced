"""Deterministic risk gate for v267."""

from typing import Any, Dict, List, Tuple


class RiskGate:
    """Hard-coded risk rules. No ML or adaptive overrides."""

    def evaluate(self, signal: Dict[str, Any], portfolio: Dict[str, Any], market: Dict[str, Any]) -> Tuple[bool, List[str]]:
        reasons = []
        approved = True

        if signal.get("confidence", 0) < 0.4:
            reasons.append("Low confidence")
            approved = False

        if market.get("anomaly_score", 0) > 0.25:
            reasons.append("High anomaly score")
            approved = False

        if market.get("atr_percentile", 0.5) > 0.85:
            reasons.append("Extreme volatility (ATR percentile)")
            approved = False

        if market.get("kumo_thickness", 0.01) < 0.002:
            reasons.append("Thin Ichimoku Kumo — weak trend structure")
            approved = False

        if market.get("supertrend_direction", 0) == -1 and signal.get("action") == "buy":
            reasons.append("Supertrend down on buy signal")
            approved = False

        if market.get("bb_width", 0.05) > 0.15 or market.get("bb_width", 0.05) < 0.01:
            reasons.append("Extreme Bollinger Band Width")
            approved = False

        if abs(market.get("cmo", 0)) > 70 and signal.get("action") == "buy":
            reasons.append("Extreme CMO on buy signal")
            approved = False

        if abs(market.get("smi_refined", 0)) > 80 and signal.get("action") == "buy":
            reasons.append("Extreme SMI on buy signal")
            approved = False

        if portfolio.get("current_heat", 0) > 0.15:
            reasons.append("Portfolio heat too high")
            approved = False

        if portfolio.get("daily_pnl_pct", 0) < -0.03:
            reasons.append("Daily loss limit approached")
            approved = False

        return approved, reasons
