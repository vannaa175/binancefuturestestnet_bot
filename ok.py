from binance.client import Client
from dotenv import load_dotenv
import os

load_dotenv()

client = Client(
    os.getenv("API_KEY"),
    os.getenv("API_SECRET"),
    testnet=True
)

try:
    print(client.futures_account_balance())
except Exception as e:
    print(e)