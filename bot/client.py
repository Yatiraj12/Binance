from binance.client import Client
from bot.logging_config import logger

class BinanceClient:
    def __init__(self, api_key, api_secret):
        try:
            self.client = Client(
                api_key,
                api_secret,
                testnet=True  # 🔥 IMPORTANT
            )

            # Force Futures Testnet URL
            self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

            logger.info("Binance TESTNET client initialized successfully")

        except Exception as e:
            logger.error(f"Error initializing Binance client: {str(e)}")
            raise

    def get_client(self):
        return self.client