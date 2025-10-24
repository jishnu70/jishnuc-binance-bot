# src/utils.py

from binance.client import Client
from src.system_config import config
from decimal import Decimal, getcontext

getcontext().prec = 12


def make_client():
    client = Client(config.API_KEY, config.API_SECRET)
    if config.TESTNET:
        client.testnet = config.TESTNET
    return client


def test_connection():
    """
    Verifies Binance Futures API connectivity and credentials.
    Returns account balance if successful.
    """
    client = make_client()
    try:
        # simple API call to check Futures account info
        balance = client.futures_account_balance()
        return {"status": "ok", "balances": balance}
    except Exception as e:
        return {"status": "error", "details": str(e)}


def get_symbol_info(client: Client, symbol: str):
    info = client.futures_exchange_info()
    for s in info["symbols"]:
        if s["symbol"] == symbol:
            return s
    raise ValueError(f"Symbol {symbol} not found")


def quantize_qty(qty: float, step_size: str):
    step = Decimal(step_size)
    q = Decimal(str(qty))
    return float((q // step) * step)


def quantize_price(price: float, tick_size: str):
    tick = Decimal(tick_size)
    p = Decimal(str(price))
    return float((p // tick) * tick)
