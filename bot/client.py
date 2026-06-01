from binance.client import Client
from dotenv import load_dotenv
import os

load_dotenv()

class BinanceClient:

    def __init__(self):

        api_key = os.getenv("API_KEY")
        api_secret = os.getenv("API_SECRET")

        print("KEY:", api_key[:5] if api_key else None)
        print("SECRET:", api_secret[:5] if api_secret else None)

        self.client = Client(
            api_key,
            api_secret,
            testnet=True
        )

    def get_client(self):
        return self.client