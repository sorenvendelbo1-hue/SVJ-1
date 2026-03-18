import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv('config.env')

API_KEY = os.getenv('POLYMARKET_API_KEY')
API_SECRET = os.getenv('POLYMARKET_API_SECRET')
BOT_NAME = os.getenv('BOT_NAME')

print(f"🤖 {BOT_NAME} er startet!")
print(f"API Key loaded: {bool(API_KEY)}")
