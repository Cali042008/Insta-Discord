import os
import time
from dotenv import load_dotenv
from instagrapi import Client
from instagrapi.extractors import extract_direct_thread
from discord_sender import send_message, send_image


def get_page(cl, thread_id, cursor=None):
    params = {
        "visual_message_return_type": "unseen",
        "direction": "older",
        "seq_id": "40065",
        "limit": "20",
    }
    if cursor:
        params["cursor"] = cursor
    raw = cl.private_request(f"direct_v2/threads/{thread_id}/", params=params)["thread"]
    return extract_direct_thread(raw), raw.get("oldest_cursor")

load_dotenv()
password = os.getenv("IG_PASS")
username = os.getenv("IG_USER")
target_id = os.getenv("12B")
my_name = os.getenv("NAME")

cl = Client()
cl.load_settings("session.json")
cl.login(username, password)
cl.dump_settings("session.json")

if os.path.exists("last_id.txt"):
    with open("last_id.txt") as f:
        last_id = f.read().strip()
else:
    last_id = None

messages_list = []
cursor=None
times=0
while True:
    breakk = 0
    thread, cursor = get_page(cl, target_id, cursor)
    for message in thread.messages:
        if message.id != last_id:
            messages_list.append(message)
        else:
            breakk = 1
            break
    if breakk == 1 or last_id==None or times==9 or not cursor:
        break
    times=times+1
if breakk == 0:
    messages_list = messages_list[:20]
names={}
for name in thread.users:
    names[name.pk] = name.username
names[str(cl.user_id)] = my_name


for message in reversed(messages_list):
    name = names.get(str(message.user_id), "unknown")
    text = message.text
    if message.item_type == "text":
        send_message(name, text)
        with open ("last_id.txt","w") as f:
            f.write(message.id)  
    else:
        if message.item_type == "media" and message.media.media_type == 1:
            send_image(name, str(message.media.thumbnail_url))
            with open ("last_id.txt","w") as f:
                        f.write(message.id)
    time.sleep(1)
