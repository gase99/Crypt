# Crypt — AI Crypto Signal Intelligence

Crypt is an AI-assisted cryptocurrency market analysis and signal platform for **Binance Spot** and **USDⓈ-M Futures**. It publishes explainable market signals through a responsive web dashboard and a Telegram bot.

> **MVP safety boundary:** Crypt is signal-only. It does not place real orders, request trading permissions, hold funds, or support withdrawals. All simulated positions are paper-trading records.

## MVP scope

- Public market data from Binance Spot and USDⓈ-M Futures; no private API keys.
- Initial watchlist: BTC, ETH, BNB, SOL, XRP, ADA, DOGE, AVAX, LINK, DOT, TRX, LTC, BCH, UNI, ETC, NEAR, APT, SUI, ARB, OP, FIL.
- Timeframes: 1m, 5m, 15m, 30m, 1h, 4h, 1d.
- Explainable technical analysis, multi-timeframe confirmation, and a transparent 0–100 signal score.
- Spot signals: BUY / NO_ACTION. Futures signals: LONG / SHORT / NO_SIGNAL.
- Entry zone, stop loss, take-profit targets, risk/reward, rationale, and expiry for every published signal.
- Signal lifecycle tracking, historical performance, backtesting, and paper trading.
- Persian-first RTL web UI and Persian Telegram notifications.

## Technology baseline

| Layer | Technology |
|---|---|
| Backend API | Python, FastAPI, Pydantic |
| Persistence | PostgreSQL, SQLAlchemy, Alembic |
| Cache / jobs | Redis, ARQ (or Celery if justified) |
| Web | React, TypeScript, Vite |
| Charts | TradingView Lightweight Charts |
| Telegram | python-telegram-bot |
| Runtime | Docker Compose |

The implementation must preserve clean boundaries between market-data ingestion, indicator calculation, strategy/scoring, signal lifecycle, delivery, and reporting.

## Repository layout (target)

```text
backend/
  app/
    api/
    core/
    market_data/
    analysis/
    strategies/
    signals/
    services/
    workers/
  tests/
frontend/
docs/
infra/
```

## Development status

This repository currently contains the initial project foundation. The next milestones are:

1. Establish backend configuration, health endpoint, and automated tests.
2. Add market-data adapters and resilient Binance public-data ingestion.
3. Implement deterministic indicators and strategy scoring with unit tests.
4. Add signal persistence and lifecycle tracking.
5. Add web dashboard and Telegram delivery.
6. Add backtesting, paper trading, observability, and deployment hardening.

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) and [docs/ROADMAP.md](docs/ROADMAP.md).

## Local development

Requirements: Python 3.11+ and Docker Compose.

The initial backend scaffold can be run with:

```bash
cd backend
python -m venv .venv
# Activate the virtual environment, then:
pip install -e ".[dev]"
uvicorn app.main:app --reload
```

Health check: `GET http://127.0.0.1:8000/health`.

## Principles

- No look-ahead bias in backtests; use only data available at decision time.
- Include fees, slippage, and futures funding assumptions in performance calculations.
- Never present a signal as guaranteed profit or personalized financial advice.
- Make signal rationale, invalidation, and data freshness visible.
- Keep secrets out of Git; use environment variables and local `.env` files.
- Prefer small, tested, reviewable changes over large rewrites.

## Disclaimer

Crypt is an analytical and educational software project, not a financial adviser or investment service. Crypto markets are volatile; signals can be wrong and losses are possible. Users are responsible for their own decisions.
