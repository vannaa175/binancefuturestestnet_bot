import argparse

from bot.client import BinanceClient
from bot.orders import OrderManager
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity
)
from bot.logging_config import setup_logger


def main():

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument(
        "--symbol",
        required=True,
        help="Trading Symbol (e.g. BTCUSDT)"
    )

    parser.add_argument(
        "--side",
        required=True,
        help="BUY or SELL"
    )

    parser.add_argument(
        "--type",
        required=True,
        help="MARKET or LIMIT"
    )

    parser.add_argument(
        "--quantity",
        required=True,
        type=float
    )

    parser.add_argument(
        "--price",
        type=float
    )

    args = parser.parse_args()

    logger = setup_logger()

    try:

        validate_side(args.side)

        validate_order_type(args.type)

        validate_quantity(args.quantity)

        if (
            args.type.upper() == "LIMIT"
            and args.price is None
        ):
            raise ValueError(
                "Price is required for LIMIT orders"
            )

        client = BinanceClient().get_client()

        order_manager = OrderManager(
            client,
            logger
        )

        print("\n===== ORDER REQUEST =====")
        print(f"Symbol   : {args.symbol}")
        print(f"Side     : {args.side}")
        print(f"Type     : {args.type}")
        print(f"Quantity : {args.quantity}")

        if args.price:
            print(f"Price    : {args.price}")

        if args.type.upper() == "MARKET":

            response = (
                order_manager.place_market_order(
                    args.symbol,
                    args.side.upper(),
                    args.quantity
                )
            )

        else:

            response = (
                order_manager.place_limit_order(
                    args.symbol,
                    args.side.upper(),
                    args.quantity,
                    args.price
                )
            )

        print("\n===== ORDER RESPONSE =====")

        print(
            f"Order ID     : {response.get('orderId')}"
        )

        print(
            f"Status       : {response.get('status')}"
        )

        print(
            f"Executed Qty : {response.get('executedQty')}"
        )

        if response.get("avgPrice"):
            print(
                f"Average Price: {response.get('avgPrice')}"
            )

        print("\nOrder placed successfully!")

    except Exception as e:

        logger.error(str(e))

        print(
            f"\nFailed to place order: {e}"
        )


if __name__ == "__main__":
    main()