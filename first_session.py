from instagrapi import Client
import os
from dotenv import load_dotenv


load_dotenv()
password = os.getenv("IG_PASS")
username = os.getenv("IG_USER")

cl = Client()

if os.path.exists("session.json"):
    cl.load_settings("session.json")

else:
    cl.dump_settings("session.json")

verification_code = input("2FA:")
cl.login(username, password, verification_code=verification_code)
cl.dump_settings("session.json")
target_id = cl.user_id_from_username("dollxiee")
print(target_id)
