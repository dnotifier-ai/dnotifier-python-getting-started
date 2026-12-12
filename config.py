import os
import sys

from dotenv import load_dotenv
from dnotifier import DNotifier

# Reads your project keys from .env (see .env.example).
# This code runs on your machine or server. Never put the secret in browser or mobile code.
load_dotenv()


def create_client() -> DNotifier:
    app_id = os.getenv("DNOTIFIER_APP_ID")
    secret = os.getenv("DNOTIFIER_SECRET")

    if not app_id or not secret or app_id == "your-app-id" or secret == "your-secret":
        print(
            "Missing keys. Copy .env.example to .env and add the App ID and Secret "
            "of your project from https://app.dnotifier.com",
            file=sys.stderr,
        )
        sys.exit(1)

    return DNotifier(
        app_id=app_id,
        secret=secret,
        user_id=os.getenv("DNOTIFIER_USER_ID") or "getting-started",
        # Use "http" for agents and workflows. "ws" is for realtime messaging.
        transport="http",
    )
