# src/stop_limit_orders.py

from src.utils import make_client, get_symbol_info, quantize_qty, quantize_price
from src.logger_setup import get_logger

logger = get_logger("stop_limit_orders")


def place_stop_limit_order(
    symbol: str,
    side: str,
    qty: float,
    stop_price: float,
    limit_price: float,
    time_in_force="GTC",
    reduce_only=False,
):
    """
    Places a stop-limit order.
    stop_price → when the order gets triggered
    limit_price → the price at which the order executes after trigger
    """
    client = make_client()
    sym_info = get_symbol_info(client, symbol)

    step_size, tick_size = None, None
    for f in sym_info["filters"]:
        if f["filterType"] == "LOT_SIZE":
            step_size = f["stepSize"]
        elif f["filterType"] == "PRICE_FILTER":
            tick_size = f["tickSize"]

    if not step_size or not tick_size:
        raise ValueError("Missing symbol filters for stop-limit order")

    qty_adj = quantize_qty(qty, step_size)
    stop_adj = quantize_price(stop_price, tick_size)
    limit_adj = quantize_price(limit_price, tick_size)

    params = {
        "symbol": symbol,
        "side": side,
        "type": "STOP",
        # "type": "STOP_MARKET",
        "stopPrice": stop_adj,
        "price": limit_adj,
        "quantity": qty_adj,
        "timeInForce": time_in_force,
        "reduceOnly": str(reduce_only).lower(),
    }

    logger.info(f"placing stop-limit order {params}")
    try:
        res = client.futures_create_order(**params)
        logger.info(f"stop_limit_response: {res}")
        return res
    except Exception as e:
        logger.exception(f"stop-limit order failed: {e}")
        raise
