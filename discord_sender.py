import httpx
import os
from dotenv import load_dotenv
import json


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

def send_image(name,image):
    load_dotenv()
    WEBHOOK = os.getenv("WEBHOOK")
    response = httpx.post(
            WEBHOOK,
            json={
                "username": name,
                "embeds": [{
    "image": {
      "url": image
    }
  }]
                # you can add embeds here, too
            },
        )
    response.raise_for_status()