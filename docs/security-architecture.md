# Cyber & Data Security Architecture (v267)

## Zero-Trust Principles
- No implicit trust for any agent, feed, or component.
- All inputs validated and sanitized.
- Credentials never exposed to analysis layers; use ContextRedactor.
- Immutable HMAC-chained audit logs with correlation IDs.

## AI-Agent Harness Isolation (inspired by zeekiankok92 patterns)
- Agents receive only fully redacted snapshots.
- Structured output validation before risk gate.
- Isolation boundaries between data ingestion, analysis, and execution.
- Expanded redaction for SSH private keys, Ethereum private key stubs, additional exchange API formats (Binance/Bybit style), refined JWT/Azure/K8s patterns.

## Key Components
- **ContextRedactor**: Pattern-based redaction of secrets, keys, tokens, private keys.
- **AuditLogger**: HMAC chaining for tamper-evident logs with expanded metadata.
- **RiskGate**: Deterministic hard rules including Supertrend direction, BB Width extremes, CMO extremes, Kumo thickness, SMI, VW-MACD, ATR percentile, anomaly score, liquidity.
- Multi-layer kill switches (strategy, account, platform).
- Rate-limit and circuit-breaker stubs on external feeds.

## Recommendations
- Use secrets manager (not .env in prod).
- Trade-only API scopes.
- Regular secret scanning in CI.
- Dependency pinning and vulnerability scans.
- Encryption at rest for any state.
