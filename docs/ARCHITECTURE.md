# Crypt System Architecture

## 1. Product boundary

Crypt is a market-analysis and notification system. The MVP consumes public Binance market data and emits explainable Spot and USDⓈ-M Futures signals. It must not submit, amend, or cancel exchange orders. It must not request withdrawal or trading-enabled API credentials.

## 2. High-level components

1. **Market data adapters** — retrieve exchange metadata, klines, ticker/mark-price data, and futures funding data from public endpoints. Normalize symbols, timestamps, and candle shapes.
2. **Data validation** — reject malformed, duplicated, out-of-order, or stale candles; record source and ingestion time.
3. **Indicator engine** — deterministic, pure calculations over closed candles. Every indicator must have unit tests and documented warm-up requirements.
4. **Strategy and scoring** — evaluate trend, momentum, volume, market structure, volatility, and higher-timeframe confirmation. Return structured evidence, not only a direction.
5. **Signal service** — create and version signals, calculate entry/stop/targets, enforce minimum score and risk/reward rules, and manage lifecycle transitions.
6. **Persistence** — PostgreSQL stores instruments, candles (where retention is enabled), signal snapshots, lifecycle events, backtest runs, and paper-trading records.
7. **Background workers** — schedule market scans, refresh data, evaluate signal outcomes, and dispatch notifications. Jobs must be idempotent and retry-safe.
8. **Delivery** — FastAPI serves the web client; Telegram bot sends concise alerts and supports read-only commands.
9. **Observability** — structured logs, health/readiness checks, job status, data freshness, and notification failure metrics.

## 3. Signal contract

A signal should include:
- Stable ID, market (SPOT or USD_M_FUTURES), symbol, direction, timeframe, strategy/version.
- Created-at timestamp, source candle close timestamp, expiry timestamp, and data freshness.
- Entry price or entry range, stop loss, TP1/TP2/TP3, and risk/reward ratios.
- Score from 0 to 100, configured threshold, and component scores.
- Human-readable reasons, invalidation conditions, and indicator snapshot.
- Lifecycle status and append-only lifecycle events.

Spot directions: BUY or NO_ACTION. Futures directions: LONG, SHORT, or NO_SIGNAL.

Lifecycle states: ACTIVE, TP1_HIT, TP2_HIT, TP3_HIT, STOP_LOSS, EXPIRED, INVALIDATED. Transitions must be deterministic, timestamped, and tested. A signal must not be silently rewritten after publication; corrections create a new version/event.

## 4. Initial scoring model

| Dimension | Weight |
|---|---:|
| Trend | 25 |
| Momentum | 20 |
| Volume | 15 |
| Market structure | 15 |
| Volatility | 10 |
| Higher-timeframe confirmation | 15 |
| **Total** | **100** |

Initial indicators: EMA 20/50/200, RSI, MACD, Bollinger Bands, ATR, Stochastic RSI, ADX, OBV, and relative volume. Structure analysis may include support/resistance, BOS/CHoCH, and divergence. These are candidate features, not claims of predictive certainty. Missing or insufficient data must reduce confidence or suppress a signal rather than fabricate values.

## 5. Data and timeframe rules

Initial symbols: BTC, ETH, BNB, SOL, XRP, ADA, DOGE, AVAX, LINK, DOT, TRX, LTC, BCH, UNI, ETC, NEAR, APT, SUI, ARB, OP, FIL (USDT pairs where listed and supported).

Timeframes: 1m, 5m, 15m, 30m, 1h, 4h, 1d.

Use closed candles for signal decisions by default. Store timestamps in UTC. Never use a candle's final high, low, close, or volume before that candle has closed. Higher-timeframe confirmation must use the latest fully closed higher-timeframe candle available at the decision timestamp.

## 6. Backtesting and paper trading

Backtests must be event-driven and avoid look-ahead bias. Model trading fees, slippage, and futures funding; document assumptions and support reproducible runs by strategy version and dataset range. Do not optimize and report on the same holdout period. Paper trading is simulation only and must be clearly labeled as such.

## 7. Security and operations

- No exchange secrets in the MVP.
- Validate and rate-limit public API inputs; handle exchange throttling and outages.
- Keep bot tokens and database credentials in environment variables.
- Do not log secrets or sensitive user data.
- Use migrations for schema changes and health/readiness checks for deployment.
- Expose data age and service status to operators.

## 8. Proposed API boundaries

- `GET /health` — process health.
- `GET /api/v1/markets` — supported instruments and markets.
- `GET /api/v1/signals` — filterable signal history/current signals.
- `GET /api/v1/signals/{id}` — signal detail and lifecycle.
- `GET /api/v1/performance` — aggregate historical performance with methodology metadata.

Endpoints beyond health are planned and must not be represented as implemented until delivered and tested.
