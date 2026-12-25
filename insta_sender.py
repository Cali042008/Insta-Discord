import os

from dotenv import load_dotenv
from instagrapi import Client

from discord_sender import send_message , send_image

load_dotenv()
password = os.getenv("IG_PASS")
username = os.getenv("IG_USER")
target_id = os.getenv("DENI")
my_name = os.getenv("NAME")

cl = Client()
cl.load_settings("session.json")
cl.login(username, password)
cl.dump_settings("session.json")

thread = cl.direct_thread(target_id, amount=10)

names = {}

for name in thread.users:
    names[name.pk] = name.username
names[str(cl.user_id)] = my_name


for message in reversed(thread.messages):
    name = names.get(str(message.user_id), "unknown")
    text = message.text
    if message.item_type == "text":
        send_message(name, text)
    else:
        if message.item_type=="media" and message.media.media_type==1:
            send_image(name,str(message.media.thumbnail_url))

