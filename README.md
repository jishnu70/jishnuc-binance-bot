# Binance USDT-M Futures CLI Bot

A **command-line** trading bot for **Binance USDT-Margined Futures**.

## Features
| Feature | Status | Weight |
|---|---|---|
| Market orders | Done | 50% |
| Limit orders | Done | |
| Stop-Limit orders | Done | |
| Input validation (symbol, qty, price, step-size) | Done | |
| Structured JSON logging (`bot.log`) | Done | 10% |
| API connection test | Done | |
| Advanced orders (OCO, TWAP, Grid) | Not implemented (bonus) | 30% |

*All mandatory items are fully functional on the Binance **testnet**.

## Project Structure

```
jishnu_binance_bot/
├─ src/
│  ├─ cli.py                # argparse entry point
│  ├─ market_orders.py
│  ├─ limit_orders.py
│  ├─ stop_limit_orders.py
│  ├─ logger_setup.py
│  ├─ system_config.py
│  └─ utils.py
├─ .env.example
├─ requirements.txt
├─ bot.log                  # generated at runtime
├─ report.pdf               # analysis + screenshots
└─ README.md
```

## Installation

```bash
# 1. Clone (or unzip the submission)
git clone https://github.com/<your-handle>/jishnu-binance-bot.git
cd jishnu-binance-bot

# 2. Virtual environment
python3 -m venv .venv
source .venv/bin/activate

# 3. Install deps
pip install -r requirements.txt

# using uv
uv sync

Tip: uv is optional – the same commands work with plain python -m.
```

### Configuration

```bash
bash cp .env.example .env
dotenv API_KEY=your_testnet_api_key
API_SECRET=your_testnet_secret
TESTNET=True
FUTURES_TESTNET_BASE=https://testnet.binancefuture.com
```

*Never commit the real `.env` file.*

## Usage

Activate the venv first:

```bash
source .venv/bin/activate
```

Test connection:

```bash
python -m src.cli test
```

Returns account balances if credentials are valid.

Market order:

```bash
python -m src.cli market --symbol BTCUSDT --side BUY --qty 0.001
```

Limit order:

```bash
python -m src.cli limit --symbol BTCUSDT --side SELL --qty 0.001 --price
59500
```

Stop-Limit order:

```bash
python -m src.cli stoplimit \
    --symbol BTCUSDT \
    --side SELL \
    --qty 0.001 \
    --stop 60000 \
    --limit 59500
```

All commands log the request, response, and any exception in `bot.log`.

## Logging

- File: `bot.log` (rotates at 5 MB, keeps 3 backups)
- Format: JSON per line
```json
{
  "time":"24-10-2025T14:32:01",
  "level":"INFO",
  "module":"cli",
  "message":"CLI market args: Namespace(...)"
}
```

Errors include full traceback (exc_info field).

## Validation Details

Parameter Validations:

- `symbol`: Must exist in `futures_exchange_info()`
- `quantity`: Quantized to `LOT_SIZE`. Step size; raises if ≤ 0.
- `price / stop / limit`: Quantized to `PRICE_FILTER.tickSize`.
- `side`: BUY or SELL only
- `reduceOnly`: Optional boolean (default False)

All helpers live in `src/utils.py`.

## What I Implemented (and why)

- CLI – argparse with sub-commands → clean UX, easy to extend.
- Separate modules – each order type in its own file → readability &
testability.
- Quantization – uses Decimal to avoid floating-point rounding errors
required by Binance.
- Reusable client – `make_client()` reads `.env` once per process.
- JSON logger – structured, searchable, and rotates automatically.
- Test command – quick health-check before placing real orders.

Advanced order types (OCO/TWAP/Grid) were not implemented because the core
requirements already cover 60% of the evaluation weight and the deadline
was tight.

## Reproducibility Checklist

- `.env` with testnet keys
- `pip install -r requirements.txt`
- Run any example command → `bot.log` created
- `report.pdf` contains screenshots (order placement, log excerpt, test
connection)

## Troubleshooting

| Symptom | Fix |
|---|---|
| Symbol not found | Use a valid futures symbol (BTCUSDT, ETHUSDT, …) |
| Quantity rounds to 0 | Increase `--qty` according to `LOT_SIZE` step
(e.g., 0.001 for BTC) |
| 401 Unauthorized | Double-check API key/secret and `TESTNET=True` |

## References

- Binance Futures API –
<https://binance-docs.github.io/apidocs/futures/en/>
- python-binance – <https://github.com/sammchardy/python-binance>
