# src/market_orders.py

from src.utils import make_client, get_symbol_info, quantize_qty
from src.logger_setup import get_logger

logger = get_logger("market_orders")


def place_market_order(symbol: str, side: str, qty: float, reduce_only=False):
    """
    side: 'BUY' or 'SELL'
    qty: contract quantity in symbol lot units (not USD)
    """
    client = make_client()
    # validation: symbol exists and qty step
    sym_info = get_symbol_info(client, symbol)
    # find lot size filter
    step_size = None
    for f in sym_info["filters"]:
        if f["filterType"] == "LOT_SIZE":
            step_size = f["stepSize"]
            break
    if step_size is None:
        raise ValueError("LOT_SIZE not found for symbol")
    qty_adj = quantize_qty(qty, step_size)
    if qty_adj <= 0:
        raise ValueError("quantity rounds to 0 with given step_size")

    params = {
        "symbol": symbol,
        "side": side,
        "type": "MARKET",
        "quantity": qty_adj,
        "reduceOnly": str(reduce_only).lower(),
    }
    logger.info(f"placing market order {params}")
    try:
        res = client.futures_create_order(**params)
        logger.info(f"order_response: {res}")
        return res
    except Exception as e:
        logger.exception(f"market order failed: {e}")
        raise
