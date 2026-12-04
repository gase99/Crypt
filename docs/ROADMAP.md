# Crypt MVP Roadmap

Work is delivered in small, reviewable phases. A phase is complete only when its acceptance criteria and automated tests pass.

## Phase 0 — Repository foundation
- [x] Define product boundary and initial architecture.
- [x] Add project README, roadmap, and architecture notes.
- [ ] Add backend runtime scaffold and health test.
- [ ] Add local development and environment templates.

## Phase 1 — Backend foundation
- [ ] FastAPI application structure and versioned API router.
- [ ] Settings validation from environment variables.
- [ ] Structured logging and consistent error responses.
- [ ] Pytest configuration, linting, formatting, and CI.
- [ ] Health and readiness checks.

## Phase 2 — Public market data
- [ ] Binance Spot and USDⓈ-M public adapters.
- [ ] Symbol/exchange metadata validation.
- [ ] Kline normalization and UTC timestamps.
- [ ] Retry, backoff, rate-limit handling, and stale-data detection.
- [ ] Mocked adapter tests; no live exchange dependency in unit tests.

## Phase 3 — Indicator engine
- [ ] EMA, RSI, MACD, Bollinger Bands, ATR, Stochastic RSI, ADX, OBV, relative volume.
- [ ] Warm-up and insufficient-data behavior.
- [ ] Deterministic unit tests against known fixtures.

## Phase 4 — Strategy and signal scoring
- [ ] Weighted score with configurable thresholds.
- [ ] Multi-timeframe confirmation using closed candles only.
- [ ] Spot BUY / NO_ACTION and Futures LONG / SHORT / NO_SIGNAL.
- [ ] Entry, stop, targets, risk/reward, rationale, expiry, invalidation.
- [ ] Strategy versioning and signal contract tests.

## Phase 5 — Persistence and lifecycle
- [ ] PostgreSQL models and Alembic migrations.
- [ ] Append-only signal lifecycle events.
- [ ] Deterministic TP/SL/expiry/invalidation evaluation.
- [ ] Idempotent workers and integration tests.

## Phase 6 — Telegram
- [ ] Persian signal notifications and configuration.
- [ ] Read-only commands for latest signals and status.
- [ ] Delivery retries, deduplication, and failure visibility.

## Phase 7 — Web dashboard
- [ ] React + TypeScript + Vite application.
- [ ] Persian RTL layout and responsive behavior.
- [ ] Market selector, timeframe filters, signal list/detail.
- [ ] Candlestick charts and lifecycle/performance views.

## Phase 8 — Backtesting and paper trading
- [ ] Reproducible event-driven backtests.
- [ ] Fees, slippage, and funding assumptions.
- [ ] Out-of-sample evaluation and anti-look-ahead tests.
- [ ] Clearly labeled simulated paper positions.

## Phase 9 — Hardening and release
- [ ] Security review and dependency audit.
- [ ] Observability, data freshness, and service alerts.
- [ ] Docker deployment and backup/migration instructions.
- [ ] User documentation and release checklist.

## Definition of done

A change is done only when:
1. Its behavior is documented.
2. Relevant automated tests pass.
3. No secrets or private exchange credentials are committed.
4. Failure and stale-data behavior are explicit.
5. The README and roadmap reflect actual implementation status.
