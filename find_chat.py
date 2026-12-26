from instagrapi import Client
import os
from dotenv import load_dotenv
from dotenv import set_key

load_dotenv()
password = os.getenv("IG_PASS")
username = os.getenv("IG_USER")
cl = Client()
cl.load_settings("session.json")
cl.login(username, password)
cl.dump_settings("session.json")
choice = input("Type 1 for a user or 2 for a group: ")
if choice == "1":
    target_id = cl.user_id_from_username(input("Please enter target's username:"))
    chat = cl.direct_thread_by_participants([target_id])
    thread = chat.get("thread") or {}
    chat_id = thread.get("thread_id")
    # print(chat.keys())
    if chat_id == None:
        print("No chat with this person!")
    else:
        set_key(".env", "THREAD_ID", str(chat_id))
        print("Saved!")
else:
    chats = cl.direct_threads(amount=20)
    for chat in chats:
        if chat.is_group == 1:
            print(f"Title:{chat.thread_title} and ID:{chat.id}")
            another_choice = input("Is this the group you want to add? Y/n ")
            if another_choice.lower() == "y":
                set_key(".env", "THREAD_ID", str(chat.id))
                print("Saved!")
                break
