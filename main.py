import requests
import random
import os
from flask import Flask, request

# توکن ربات روبیکا
TOKEN = "CBHEJ0JTUBAFTBHICISBLDIGNARFAXNJUWIHCJOCZHCYCWEUZBDLFROYSVJWIWMU"

# لینک API روبیکا
API_URL = f"https://api.rubika.ir/botCBHEJ0JTUBAFTBHICISBLDIGNARFAXNJUWIHCJOCZHCYCWEUZBDLFROYSVJWIWMU"

# اپ Flask
app = Flask(__name__)

# دکمه‌ها
START_KEYBOARD = {
    "keyboard": [
        [{"text": "شروع بازی 🎮"}],
        [{"text": "درباره ربات ℹ"}]
    ],
    "resize_keyboard": True
}

GAME_KEYBOARD = {
    "keyboard": [
        [{"text": "سنگ 🪨"}, {"text": "کاغذ 📄"}, {"text": "قیچی ✂"}],
        [{"text": "برگشت 🔙"}]
    ],
    "resize_keyboard": True
}

# لیست حرکات
CHOICES = ["سنگ 🪨", "کاغذ 📄", "قیچی ✂"]

# شروع بازی
@app.route('/receiveUpdate', methods=['POST'])
def receive_update():
    update = request.get_json()
    if "message" in update:
        chat_id = update["message"]["chat"]["id"]
        text = update["message"].get("text", "")

        if text == "/start" or text == "شروع بازی 🎮":
            send_message(
                chat_id,
                "به ربات سنگ کاغذ قیچی خوش آمدید!\nمن اینجا هستم تا با شما بازی کنم!\nیکی از گزینه‌ها رو انتخاب کنید:",
                GAME_KEYBOARD
            )

        elif text in CHOICES:
            bot_choice = random.choice(CHOICES)
            result = check_winner(text, bot_choice)
            send_message(chat_id, f"شما: {text}\nربات: {bot_choice}\n\nنتیجه: {result}", GAME_KEYBOARD)

        elif text == "درباره ربات ℹ":
            send_message(
                chat_id,
                "نام: بات سنگ کاغذ قیچی روبیکا\nنام‌کاربری: @SANGKAGHAZGHICHI_bot\nسازنده: @persian_erfan\n\nبرای شروع کلمه /start را ارسال کنید.",
                START_KEYBOARD
            )

        elif text == "برگشت 🔙":
            send_message(chat_id, "منوی اصلی:", START_KEYBOARD)

    return "OK"

def send_message(chat_id, text, keyboard=None):
    payload = {
        "chat_id": chat_id,
        "text": text,
        "reply_markup": keyboard
    }
    requests.post(f"{API_URL}/sendMessage", json=payload)

def check_winner(user, bot):
    if user == bot:
        return "مساوی 😐"
    elif (user == "سنگ 🪨" and bot == "قیچی ✂") or \
         (user == "کاغذ 📄" and bot == "سنگ 🪨") or \
         (user == "قیچی ✂" and bot == "کاغذ 📄"):
        return "شما بردید 🎉"
    else:
        return "ربات برد 😎"

# اجرا روی Render یا لوکال
if __name__ == "__main__":
    PORT = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=PORT)
