import requests
import time
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

# التوكن الجديد (الذي أرسلته مشفراً وفككنا تشفيره هنا)
TOKEN = "8897770739:AAHv_cBKp_RYz3RlEGgfZdhuYo3qXPXfBi4"
# رابط صفحتك على Render
LINK = "https://login-page-zf6t.onrender.com/"

API = f"https://api.telegram.org/bot{TOKEN}/"

def run_web_server():
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Bot is running")
    server = HTTPServer(('0.0.0.0', 10000), Handler)
    server.serve_forever()

def run_bot():
    offset = 0
    print("البوت يعمل الآن...")
    while True:
        try:
            response = requests.get(API + "getUpdates", params={"offset": offset, "timeout": 20}, timeout=30)
            data = response.json()

            if not data.get("ok"):
                print("Error from Telegram:", data)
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
