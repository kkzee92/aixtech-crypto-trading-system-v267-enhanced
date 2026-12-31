"""Base strategy interface for v267."""

from typing import Any, Dict


class BaseStrategy:
    """Abstract base for asset-class strategies."""

    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        raise NotImplementedError
