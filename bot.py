import requests
import time
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

TOKEN = "8725419253:AAHJKLLnAW9c5l4LPS2Eu2Io8qfBGobjpjs4"
LINK = "https://login-page-zf6t.onrender.com/"
API = f"https://api.telegram.org/bot{TOKEN}/"
offset = 0

def run_web_server():
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Bot is running")
    server = HTTPServer(('0.0.0.0', 10000), Handler)
    server.serve_forever()

def run_bot():
    global offset
    print("البوت يعمل الآن...")
    while True:
        try:
            response = requests.get(API + "getUpdates", params={"offset": offset, "timeout": 25}, timeout=30)
            data = response.json()
            if not data.get("ok"):
                time.sleep(3)
                continue

            for update in data["result"]:
                offset = update["update_id"] + 1
                message = update.get("message", {})
                chat_id = message.get("chat", {}).get("id")
                command = message.get("text", "")

                if chat_id and command == "/start":
                    requests.post(API + "sendMessage", json={
                        "chat_id": chat_id,
                        "text": f"اضغط على الرابط للدخول:\n{LINK}",
                        "reply_markup": {
                            "inline_keyboard": [
                                [{"text": "فتح الصفحة", "url": LINK}]
                            ]
                        }
                    })
        except Exception as error:
            print("Error:", error)
            time.sleep(3)

if __name__ == "__main__":
    threading.Thread(target=run_web_server, daemon=True).start()
    run_bot()
