from flask import Flask, request
import requests
import os

app = Flask(__name__)

TOKEN = "ISI_TOKEN_LO"

def kirim_pesan(chat_id, text):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={
        "chat_id": chat_id,
        "text": text
    })

@app.route('/')
def home():
    return "Bot hidup bro 😎"

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.get_json()
    print(data)

    if "message" in data:
        chat_id = data["message"]["chat"]["id"]
        text = data["message"].get("text", "")

        kirim_pesan(chat_id, f"Lo bilang: {text}")

    return "ok"

app.run(host="0.0.0.0", port=81)
