import argparse
from core.engine import place_order
from core.logger import setup_logger
from core.utils import normalize_input
import logging

setup_logger()

def main():
    parser = argparse.ArgumentParser(description="TradeCLI Pro")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--qty", required=True, type=float)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:
        symbol = normalize_input(args.symbol)
        side = normalize_input(args.side)
        order_type = normalize_input(args.type)

        if order_type not in ["MARKET", "LIMIT"]:
            raise ValueError("Only MARKET and LIMIT allowed")

        if side not in ["BUY", "SELL"]:
            raise ValueError("Side must be BUY/SELL")

        if order_type == "LIMIT" and not args.price:
            raise ValueError("LIMIT order needs price")

        print("\n📌 ORDER REQUEST")
        print(vars(args))

        result = place_order(
            symbol,
            side,
            order_type,
            args.qty,
            args.price
        )

        logging.info(f"Order success: {result}")

        print("\n✅ SUCCESS")
        print(result)

    except Exception as e:
        logging.error(str(e))
        print(f"\n❌ ERROR: {str(e)}")


if __name__ == "__main__":
    main()