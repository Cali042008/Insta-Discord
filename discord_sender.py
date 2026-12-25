import httpx
import os
from dotenv import load_dotenv


def send_message(name, text):
    load_dotenv()
    WEBHOOK = os.getenv("WEBHOOK")
    response = httpx.post(
        WEBHOOK,
        json={
            "username": name,
            "content": text,
            # you can add embeds here, too
        },
    )
    response.raise_for_status()
