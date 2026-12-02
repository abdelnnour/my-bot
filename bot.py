import requests
import time
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

TOKEN = "8725419253:AAHJKLLnAW9c5l4LPS2Eu2Io8qfBGobjpjs4"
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
                print("خطأ في تلغرام:", data)
                time.sleep(3)
                continue

            for update in data["result"]:
                offset = update["update_id"] + 1
                message = update.get("message", {})
                chat_id = message.get("chat", {}).get("id")
                text = message.get("text", "")

                if chat_id and text == "/start":
                    print("استلمت /start من:", chat_id)
                    res = requests.post(API + "sendMessage", json={
                        "chat_id": chat_id,
                        "text": "مرحباً! البوت يعمل الآن."
                    })
                    print("نتيجة الإرسال:", res.text)
                    
        except Exception as error:
            print("Error:", error)
            time.sleep(3)

if __name__ == "__main__":
    threading.Thread(target=run_web_server, daemon=True).start()
    run_bot()
