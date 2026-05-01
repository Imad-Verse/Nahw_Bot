import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Get the absolute path to the .env file
env_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=env_path)

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

REQUIRED_CHANNELS = [
    "@alShehabDz", 
    "@chiliashop_dz"
] 

ADMIN_ID = 362464035
BOT_USERNAME = "NahwProBot" 
DEV_LINK = "https://t.me/abulharith_imad"

# Validate essential tokens
if not TELEGRAM_TOKEN:
    print(f"❌ Error: TELEGRAM_TOKEN غير موجود في {env_path}")
    sys.exit(1)

if not GROQ_API_KEY:
    print(f"❌ Error: GROQ_API_KEY غير موجود في {env_path}")
    sys.exit(1)
