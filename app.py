from flask import Flask, request
import requests
import os

app = Flask(__name__)

TOKEN = "TOKEN_BOT_LO"

def kirim_pesan(chat_id, text):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": chat_id, "text": text})

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.get_json()

    if "message" in data:
        chat_id = data["message"]["chat"]["id"]
        text = data["message"].get("text", "")

        print(f"{chat_id}: {text}")

        # contoh respon
        kirim_pesan(chat_id, f"Lo bilang: {text}")

    return "ok"

@app.route('/')
def home():
    return "Bot hidup bro 😎"

if __name__ == "__main__":
    app.run()