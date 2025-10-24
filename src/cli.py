# src/cli.py

import argparse
from src.market_orders import place_market_order
from src.limit_orders import place_limit_order
from src.stop_limit_orders import place_stop_limit_order
from src.logger_setup import get_logger

logger = get_logger("cli")


def main():
    parser = argparse.ArgumentParser(
        prog="binance_bot", description="CLI for Binance USDT-M Futures bot"
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_market = sub.add_parser("market", help="Place market order")
    p_market.add_argument("--symbol", required=True)
    p_market.add_argument("--side", required=True, choices=["BUY", "SELL"])
    p_market.add_argument("--qty", required=True, type=float)

    p_limit = sub.add_parser("limit", help="Place limit order")
    p_limit.add_argument("--symbol", required=True)
    p_limit.add_argument("--side", required=True, choices=["BUY", "SELL"])
    p_limit.add_argument("--qty", required=True, type=float)
    p_limit.add_argument("--price", required=True, type=float)

    p_stop = sub.add_parser("stoplimit", help="Place stop-limit order")
    p_stop.add_argument("--symbol", required=True)
    p_stop.add_argument("--side", required=True, choices=["BUY", "SELL"])
    p_stop.add_argument("--qty", required=True, type=float)
    p_stop.add_argument("--stop", required=True, type=float, help="Stop price trigger")
    p_stop.add_argument(
        "--limit", required=True, type=float, help="Limit price after trigger"
    )

    p_test = sub.add_parser("test", help="Test Binance API connection")

    args = parser.parse_args()
    if args.cmd == "market":
        logger.info(f"CLI market args: {args}")
        res = place_market_order(args.symbol, args.side, args.qty)
        print(res)
    elif args.cmd == "limit":
        logger.info(f"CLI limit args: {args}")
        res = place_limit_order(args.symbol, args.side, args.qty, args.price)
        print(res)
    elif args.cmd == "stoplimit":
        logger.info(f"CLI stop-limit args: {args}")
        res = place_stop_limit_order(
            args.symbol, args.side, args.qty, args.stop, args.limit
        )
        print(res)
    elif args.cmd == "test":
        from src.utils import test_connection

        res = test_connection()
        logger.info(f"test_connection result: {res}")
        print(res)


if __name__ == "__main__":
    main()
