from bot.logging_config import logger
import random

class OrderService:
    def __init__(self, client):
        self.client = client

    def place_order(self, symbol, side, order_type, quantity, price=None):
        try:
            logger.info(f"Placing {order_type} order: {symbol} {side} {quantity}")

            # 🔥 MOCK RESPONSE (Simulated)
            response = {
                "orderId": random.randint(10000, 99999),
                "status": "FILLED",
                "executedQty": quantity,
                "avgPrice": price if price else 70000
            }

            logger.info(f"Mock Order Response: {response}")
            return response

        except Exception as e:
            logger.error(f"Order failed: {str(e)}")
            raise