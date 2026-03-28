from .client import client
import logging


def place_order(symbol, side, order_type, quantity, price=None):
    try:
        logging.info(f"Placing order: {symbol}, {side}, {order_type}, {quantity}, {price}")

        # MARKET ORDER
        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity,
                positionSide="BOTH"   # important for futures
            )

        # LIMIT ORDER
        elif order_type == "LIMIT":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC",
                positionSide="BOTH"
            )

        else:
            raise ValueError("Unsupported order type")

        logging.info(f"Order Response: {order}")

        return order

    except Exception as e:
        logging.error(f"API Error: {str(e)}")
        print("API ERROR:", str(e))   # for terminal visibility
        return {"error": str(e)}