# src/limit_orders.py

from src.utils import make_client, get_symbol_info, quantize_qty, quantize_price
from src.logger_setup import get_logger

logger = get_logger("limit_orders")


def place_limit_order(
    symbol: str,
    side: str,
    qty: float,
    price: float,
    time_in_force="GTC",
    reduce_only=False,
):
    client = make_client()
    sym_info = get_symbol_info(client, symbol)

    # find step sizes
    step_size = None
    tick_size = None
    for f in sym_info["filters"]:
        if f["filterType"] == "LOT_SIZE":
            step_size = f["stepSize"]
        if f["filterType"] == "PRICE_FILTER":
            tick_size = f["tickSize"]
    if not step_size or not tick_size:
        raise ValueError("Missing symbol filters")

    qty_adj = quantize_qty(qty, step_size)
    price_adj = quantize_price(price, tick_size)
    if qty_adj <= 0:
        raise ValueError("quantity rounds to 0 with given step_size")

    params = {
        "symbol": symbol,
        "side": side,
        "type": "LIMIT",
        "timeInForce": time_in_force,
        "quantity": qty_adj,
        "price": price_adj,
        "reduceOnly": str(reduce_only).lower(),
    }
    logger.info(f"placing limit order {params}")
    try:
        res = client.futures_create_order(**params)
        logger.info(f"order_response: {res}")
        return res
    except Exception as e:
        logger.exception(f"limit order failed: {e}")
        raise
