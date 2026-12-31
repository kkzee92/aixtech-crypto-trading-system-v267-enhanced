# aixtech-crypto-trading-system-v267-enhanced

**v267 Enhanced Paper-Only Cryptocurrency Trading Information System**

Multi-factor adaptive strategies tailored per asset class (BTC, ETH, Major Alts, Mid/Small Caps, Stables, DeFi), refined technical indicators with multi-horizon alignment, **regime-adaptive dynamic weights**, adaptive confluence scoring (prior proxies + **Ichimoku Kumo, refined SMI, VW-MACD, Supertrend full, Bollinger Band Width (BBW), Chande Momentum Oscillator (CMO)**), advanced anomaly detection, and strengthened zero-trust cyber/data security architecture incorporating AI-agent harness patterns, expanded context redaction, structured output validation, and immutable audit chaining from zeekiankok92 and prior versions.

> **Educational / Research / Paper-Trading Framework Only**  
> This is **not** a production trading bot. Never use real API keys with withdrawal or transfer permissions. Prefer fully isolated paper trading, testnets, or simulated environments. The authors accept no liability for any losses.

## Key Enhancements in v267

- **Adaptive multi-factor strategies**: Regime-aware dynamic weighted confluence scoring (trending vs ranging vs volatile adjustments using ATR percentile + Kumo thickness + BBW), volatility-adjusted thresholds and size scaling, refined multi-horizon (all prior + **Supertrend direction/strength, BB Width for squeeze/expansion, CMO for momentum quality**), momentum and volume filters.
- **New indicators/proxies**: Full Supertrend with direction and distance; Bollinger Band Width for volatility regime and squeeze detection; Chande Momentum Oscillator (CMO) for pure momentum without volume bias.
- **Improved asset-class specialization**: Distinct adaptive parameters and weight profiles for BTC (conservative, high Supertrend/Kumo/BBW/CMO preference), ETH (funding + relative + Supertrend + CMO), Alts (liquidity-ranked + Supertrend + BBW), DeFi (higher controls + on-chain + Supertrend + CMO + BBW).
- **Advanced anomaly & regime detection**: Pre-filters with dynamic thresholds driven by ATR percentile, Kumo thickness, and BBW; Supertrend + CMO + prior indicators for trend strength; regime-aware size scaling and weight adjustment.
- **Strengthened zero-trust & data security**: Expanded redacted agent contexts (additional patterns for SSH private keys, Ethereum-style private keys stubs, more exchange API formats like Binance/Bybit, refined JWT/Azure/K8s); no raw keys; deterministic risk gates with tighter Supertrend/BBW/CMO checks; HMAC-chained immutable audit logs with correlation IDs and expanded metadata; multi-layer kill switches; input validation; AI-agent harness isolation patterns from zeekiankok92 (anything-llm / paperclip / ARTEX inspired); structured signal validation; rate-limit and circuit-breaker stubs.
- **New utilities**: Enhanced context redactor (SSH + ETH keys + expanded exchange), stronger audit chaining, Supertrend/BBW/CMO integration stubs, improved signal schema validation.
- **Builds on**: v266, prior aixtech series, and patterns from https://github.com/zeekiankok92.

## Architecture Overview

```
Data Ingestion (WebSocket + REST fallback + anomaly pre-filter + multi-source + prior + Supertrend + BBW + CMO)
        ↓
Multi-Agent Analysis Layer (specialists — fully redacted snapshots only)
        ↓
Multi-Factor Strategy Modules (per asset class + adaptive indicators + regime-adaptive weighted confluence)
        ↓
Deterministic Risk Gate (hard-coded rules + anomaly + volatility + Supertrend + BBW + CMO + prior filters + liquidity + ...)
        ↓
Paper / Simulated Execution Engine
        ↓
Immutable Audit Log + State Store + Monitoring / Kill Switch
```

See `docs/` for detailed architecture, security, and strategy documentation.

## Asset-Class Strategies (Enhanced v267)

| Asset Class          | Primary Style                          | Key Indicators                              | Risk Profile |
|----------------------|----------------------------------------|---------------------------------------------|--------------|
| BTC                  | Adaptive multi-horizon trend + regime + Supertrend/BBW/CMO | All prior + Supertrend, BB Width, CMO, Kumo/SMI/VW-MACD | Lower        |
| ETH                  | Trend + funding + relative strength    | All prior + Supertrend, CMO, BBW           | Medium       |
| Major Alts           | Momentum + relative strength ranking   | All prior + Supertrend, BBW, CMO          | Medium       |
| Mid/Small Caps       | High-vol breakout with liquidity filter| All prior + Supertrend, BBW, ATR percentile| Higher       |
| Stablecoins          | Peg deviation + yield monitoring       | Price deviation, Funding                    | Lowest       |
| DeFi tokens          | Technical + on-chain / narrative       | TVL proxy + Supertrend + CMO + BBW         | Higher       |

## Quick Start (Paper Mode)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

cp config/example.env .env
# Edit .env carefully — never commit secrets

python -m src.main --mode paper --strategy btc_trend
```

## Security Checklist (Zero-Trust Focus)

- [ ] API keys only in env / secrets manager; trade-only scope (no withdraw)
- [ ] Agents never receive raw credentials; use redaction utilities
- [ ] IP allowlisting + TLS 1.3 + certificate pinning where possible
- [ ] Pre-trade risk gates + anomaly thresholds active
- [ ] Kill switches tested at strategy, account, and platform levels
- [ ] Immutable audit logs with HMAC chaining or signed entries
- [ ] Regular key rotation and secret scanning in CI
- [ ] Dependency pinning + vulnerability scanning
- [ ] Agent isolation, redacted context, input validation, structured output (AI harness patterns from zeekiankok92)
- [ ] Encryption at rest for state; least-privilege access controls
- [ ] Supertrend/BBW/CMO/regime filters to avoid low-strength entries
- [ ] Rate-limit and circuit-breaker stubs on data feeds
- [ ] Order-flow, CVD, Supertrend, BBW, and CMO divergence monitoring for anomalies

## Disclaimer

Cryptocurrency trading involves substantial risk of loss. This software is provided solely for educational and research purposes. No guarantees of profitability or safety are made.

## License

MIT License — see [LICENSE](LICENSE).
