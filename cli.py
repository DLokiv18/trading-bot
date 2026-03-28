import argparse
import logging

from bot.orders import place_order
from bot.validators import validate_input
from bot.logging_config import setup_logging


def main():
    setup_logging()

    parser = argparse.ArgumentParser(description="Trading Bot CLI")

    parser.add_argument("--symbol", required=True, help="Trading symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--quantity", type=float, required=True, help="Order quantity")
    parser.add_argument("--price", type=float, help="Price (required for LIMIT)")

    args = parser.parse_args()

    try:
        # Validate input
        validate_input(args.symbol, args.side, args.type, args.quantity, args.price)

        print("\n📤 Order Request:")
        print(f"Symbol: {args.symbol}")
        print(f"Side: {args.side}")
        print(f"Type: {args.type}")
        print(f"Quantity: {args.quantity}")
        if args.type == "LIMIT":
            print(f"Price: {args.price}")

        # Place order
        order = place_order(
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        logging.info(f"Order Request: {vars(args)}")
        logging.info(f"Order Response: {order}")

        print("\n📥 Order Response:")

        if "error" in order:
            print("❌ Failed:", order["error"])
        else:
            print("✅ Success")
            print(f"Order ID: {order.get('orderId')}")
            print(f"Status: {order.get('status')}")
            print(f"Executed Qty: {order.get('executedQty')}")
            print(f"Avg Price: {order.get('avgPrice')}")

    except Exception as e:
        logging.error(str(e))
        print("❌ Error:", str(e))


if __name__ == "__main__":
    main()