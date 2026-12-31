# Strategies per Asset Class (v267)

All strategies use adaptive multi-factor confluence with regime awareness (ATR percentile + Kumo thickness + BB Width).

## BTC
Conservative trend-following. High weight on Supertrend direction/strength, Ichimoku Kumo breakout/thickness, BB Width (avoid extremes), CMO, refined SMI, VW-MACD, multi-horizon EMAs, prior proxies. Lower size hints.

## ETH
Trend + funding rate + relative strength to BTC. Incorporates Supertrend, CMO, BBW, Kumo.

## Major Alts
Momentum + relative strength ranking. Liquidity filters + Supertrend/BBW confirmation.

## Mid/Small Caps
Higher volatility breakouts with strict liquidity and anomaly gates. Supertrend + BBW + CMO filters.

## Stablecoins
Peg deviation monitoring only. Minimal risk.

## DeFi
Technical + on-chain proxies (TVL change) + Supertrend/CMO/BBW. Higher controls.

See src/strategies/ for implementations. All paper-mode only.
