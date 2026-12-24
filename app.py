import requests
import time
import os
import re

TOKEN = os.getenv("RUBIKA_TOKEN")
BASE = f"https://botapi.rubika.ir/v3/{TOKEN}"

BAD_WORDS = [
    "احمق",
    "بی شعور",
    "بی‌شعور",
    "نفهم",
    "عوضی",
    "آشغال",
    "کثافت",
    "بی‌ناموس",
    "بی‌شرف",
    "حرومزاده",
    "جاکش",
    "کسکش",
    "خفه شو",
    "زر نزن",
    "گمشو"
]

def clean(text):
    text = text.lower()
    text = text.replace("ي", "ی").replace("ك", "ک")
    text = text.replace("\u200c", " ")
    return " ".join(text.split())

offset_id = None

print("BOT STARTED")

while True:
    try:
        data = {"limit": 10}
        if offset_id:
            data["offset_id"] = offset_id

        result = requests.post(
            BASE + "/getUpdates",
            json=data,
            timeout=20
        ).json()

        if result.get("status") == "OK":
            updates = result.get("data", {})

            for update in updates.get("updates", []):
                if update.get("type") != "NewMessage":
                    continue

                msg = update.get("new_message", {})
                chat_id = update.get("chat_id")
                message_id = msg.get("message_id")

                if msg.get("sender_type") != "User":
                    continue

                text = clean(msg.get("text", ""))

                if any(word in text for word in BAD_WORDS):
                    requests.post(
                        BASE + "/deleteMessage",
                        json={
                            "chat_id": chat_id,
                            "message_id": message_id
                        },
                        timeout=20
                    )

            offset_id = updates.get("next_offset_id", offset_id)

        time.sleep(1)

    except Exception as e:
        print("Error:", e)
        time.sleep(3)
    
