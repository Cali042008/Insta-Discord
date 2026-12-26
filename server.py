from insta_sender import send
import os
import time
from dotenv import load_dotenv
from instagrapi import Client
from instagrapi.extractors import extract_direct_thread
from discord_sender import send_message, send_image
import random
import httpx
from instagrapi.exceptions import ClientConnectionError

load_dotenv()
password = os.getenv("IG_PASS")
username = os.getenv("IG_USER")
target_id = os.getenv("12B")
my_name = os.getenv("NAME")

cl = Client()
cl.load_settings("session.json")
cl.login(username, password)
cl.dump_settings("session.json")
while True :
    try:
      send(cl, target_id, my_name)
    except (ClientConnectionError, httpx.HTTPError) as e:
       print("Connection problem, trying again later:", e)
    time.sleep(random.randrange(180,300))