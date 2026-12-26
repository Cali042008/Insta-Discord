import os
import random
import time

import httpx
from dotenv import load_dotenv
from instagrapi import Client
from instagrapi.exceptions import ClientConnectionError

from insta_sender import send

load_dotenv()
password = os.getenv("IG_PASS")
username = os.getenv("IG_USER")
target_id = os.getenv("THREAD_ID")
my_name = os.getenv("NAME")

cl = Client()
cl.load_settings("session.json")
cl.login(username, password)
cl.dump_settings("session.json")
while True:
    try:
        send(cl, target_id, my_name)
    except (ClientConnectionError, httpx.HTTPError) as e:
        print("Connection problem, trying again later:", e)
    time.sleep(random.randrange(180, 300))
