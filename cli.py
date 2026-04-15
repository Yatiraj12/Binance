import argparse
import os

from bot.client import BinanceClient
from bot.orders import OrderService
from bot.validators import validate_order
from bot.logging_config import logger


def main():
    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")

    parser.add_argument("--symbol", required=True, help="Trading symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float, help="Required for LIMIT orders")

    args = parser.parse_args()

    try:
        # Validate input
        validate_order(args.symbol, args.side, args.type, args.quantity, args.price)

        # API Keys (set your keys here OR use env variables)
        API_KEY = os.getenv("BINANCE_API_KEY", "1dJlwJd5fqsZHZM85u2rY09kfLvXDr2UaEwbfhK5QgXiBvdppIgOs4Rn8CFX3diC")
        API_SECRET = os.getenv("BINANCE_API_SECRET", "96HAA9Qi578FyNlxQHXFrVBrAgOmfbTHfOOFsrWTiRGrik6NMBiFrdmzHUJAnGyS")

        # Initialize client
        client = BinanceClient(API_KEY, API_SECRET).get_client()

        # Order service
        order_service = OrderService(client)

        # Print order summary
        print("\n===== ORDER SUMMARY =====")
        print(f"Symbol: {args.symbol}")
        print(f"Side: {args.side}")
        print(f"Type: {args.type}")
        print(f"Quantity: {args.quantity}")
        if args.type == "LIMIT":
            print(f"Price: {args.price}")

        # Place order
        response = order_service.place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price
        )

        # Print response
        print("\n===== RESPONSE =====")
        print(f"Order ID: {response.get('orderId')}")
        print(f"Status: {response.get('status')}")
        print(f"Executed Qty: {response.get('executedQty')}")
        print(f"Avg Price: {response.get('avgPrice', 'N/A')}")

        print("\n✅ SUCCESS")

    except Exception as e:
        logger.error(str(e))
        print(f"\n❌ ERROR: {str(e)}")


if __name__ == "__main__":
    main()