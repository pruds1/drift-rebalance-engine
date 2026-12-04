"""Tolerance-band rebalancing."""

from __future__ import annotations


def plan(values: dict[str, float], targets: dict[str, float], band: float = 0.05) -> dict:
    if band < 0:
        raise ValueError("Band cannot be negative")
    if not targets or abs(sum(targets.values()) - 1.0) > 1e-8:
        raise ValueError("Targets must sum to 1")
    if any(weight < 0 for weight in targets.values()):
        raise ValueError("Targets cannot be negative")
    total = sum(values.get(symbol, 0.0) for symbol in set(values) | set(targets))
    if total <= 0:
        raise ValueError("Portfolio value must be positive")
    weights = {symbol: values.get(symbol, 0.0) / total for symbol in targets}
    drifted = [symbol for symbol, target in targets.items() if abs(weights[symbol] - target) > band + 1e-12]
    if not drifted:
        return {"rebalance": False, "weights": weights, "trades": []}
    trades = []
    for symbol, target in sorted(targets.items()):
        amount = target * total - values.get(symbol, 0.0)
        if abs(amount) > 1e-8:
            trades.append({"symbol": symbol, "amount": amount, "side": "BUY" if amount > 0 else "SELL"})
    return {"rebalance": True, "weights": weights, "trades": trades}
