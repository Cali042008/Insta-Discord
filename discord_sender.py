import os

import httpx
from dotenv import load_dotenv


def send_message(name, text, pfp):
    load_dotenv()
    WEBHOOK = os.getenv("WEBHOOK")
    response = httpx.post(
        WEBHOOK,
        json={
            "username": name,
            "content": text,
            "avatar_url": pfp,
            # you can add embeds here, too
        },
    )
    response.raise_for_status()


def send_image(name, image, pfp):
    load_dotenv()
    WEBHOOK = os.getenv("WEBHOOK")
    response = httpx.post(
        WEBHOOK,
        json={
            "username": name,
            "embeds": [{"image": {"url": image}}],
            "avatar_url": pfp,
            # you can add embeds here, too
        },
    )
    response.raise_for_status()
