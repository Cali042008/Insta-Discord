import os
import time

from instagrapi.extractors import extract_direct_thread

from discord_sender import send_image, send_message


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


def send(cl, target_id, my_name):
    if os.path.exists("last_id.txt"):
        with open("last_id.txt") as f:
            last_id = f.read().strip()
    else:
        last_id = None
    messages_list = []
    cursor = None
    times = 0
    while True:
        breakk = 0
        thread, cursor = get_page(cl, target_id, cursor)
        for message in thread.messages:
            if message.id != last_id:
                messages_list.append(message)
            else:
                breakk = 1
                break
        if breakk == 1 or last_id == None or times == 9 or not cursor:
            break
        times = times + 1
    if breakk == 0:
        messages_list = messages_list[:20]
    names = {}
    pics = {}
    for name in thread.users:
        names[name.pk] = name.username
        pics[name.pk] = str(name.profile_pic_url)
    names[str(cl.user_id)] = my_name
    pics[str(cl.user_id)] = (
        "https://external-content.duckduckgo.com/iu/?u=https%3A%2F%2Fdiscoelysium.wiki.gg%2Fimages%2FPortrait_you.png%3F367f94&f=1&nofb=1&ipt=5e1c3bc889c89c108558634a871824039835794b510515ebd9babcdaa5b0352b&ipo=images"
    )

    for message in reversed(messages_list):
        name = names.get(str(message.user_id), "unknown")
        text = message.text
        pfp = pics.get(
            str(message.user_id),
            "https://external-content.duckduckgo.com/iu/?u=https%3A%2F%2Ftse1.mm.bing.net%2Fth%2Fid%2FOIP.zBMHPdVPHzgnxy3GFVSnOgHaKR%3Fr%3D0%26pid%3DApi&f=1&ipt=6d0d13a5b0a4fc5096046d7801fadc7948f55d14281807065cf45bb9db93806b&ipo=images",
        )
        if message.item_type == "text":
            send_message(name, text, pfp)
            with open("last_id.txt", "w") as f:
                f.write(message.id)
        else:
            if message.item_type == "media" and message.media.media_type == 1:
                send_image(name, str(message.media.thumbnail_url), pfp)
                with open("last_id.txt", "w") as f:
                    f.write(message.id)
        time.sleep(1)
