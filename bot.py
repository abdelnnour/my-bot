import requests
import time

# التوكن الخاص بك
TOKEN = "8725419253:AAHJLLnAW9c5l4LPS2Eu2Io8qfBGojbpjs4"
# رابط صفحتك على Render
LINK = "https://login-page-zf6t.onrender.com/"

API = f"https://api.telegram.org/bot{TOKEN}/"

offset = 0

print("البوت يعمل الآن...")

while True:
    try:
        response = requests.get(
            API + "getUpdates",
            params={"offset": offset, "timeout": 25},
            timeout=30
        )
        data = response.json()

        if not data.get("ok"):
            print(data)
            time.sleep(3)
            continue

        for update in data["result"]:
            offset = update["update_id"] + 1
            message = update.get("message", {})
            chat_id = message.get("chat", {}).get("id")
            command = message.get("text", "")

            if chat_id and command == "/start":
                # إرسال الرسالة مع الرابط والزر
                requests.post(
                    API + "sendMessage",
                    json={
                        "chat_id": chat_id,
                        "text": f"اضغط على الرابط للدخول:\n{LINK}",
                        "reply_markup": {
                            "inline_keyboard": [
                                [{"text": "فتح الصفحة", "url": LINK}]
                            ]
                        }
                    }
                )

    except Exception as error:
        print("Error:", error)
        time.sleep(3)
