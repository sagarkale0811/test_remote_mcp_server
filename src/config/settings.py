
from dotenv import load_dotenv
import os

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Gmail OAuth credentials
GMAIL_CLIENT_ID = os.getenv("GMAIL_CLIENT_ID")
GMAIL_CLIENT_SECRET = os.getenv("GMAIL_CLIENT_SECRET")

OAUTH_STORAGE_ENCRYPTION_KEY = os.getenv(
    "OAUTH_STORAGE_ENCRYPTION_KEY"
)

if not OAUTH_STORAGE_ENCRYPTION_KEY:
    raise ValueError(
        "OAUTH_STORAGE_ENCRYPTION_KEY is missing from .env"
    )