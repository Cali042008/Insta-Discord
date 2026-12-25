from instagrapi import Client
import os
from dotenv import load_dotenv
from discord_sender import send_message


load_dotenv()
password = os.getenv("IG_PASS")
username= os.getenv("IG_USER")
target_id=os.getenv("DENI")

cl = Client()
cl.load_settings("session.json")
cl.login(username, password)
cl.dump_settings("session.json")

messages = cl.direct_messages(target_id, amount=10)

for message in messages:
     message_real=message.text
     user=message.user_id
     type=message.item_type
     if type != "text":
      continue
     send_message(user,message_real)

