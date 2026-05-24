import json

FILE = "data/chat.json"


def save_chat(user, bot):
    data = {
        "user": user,
        "bot": bot
    }

    try:
        with open(FILE, "r") as f:
            chats = json.load(f)
    except:
        chats = []

    chats.append(data)

    with open(FILE, "w") as f:
        json.dump(chats, f, indent=4)