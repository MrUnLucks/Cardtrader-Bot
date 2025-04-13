from telegram.ext import Application
from dotenv import load_dotenv
import os
import requests

load_dotenv()
TELEGRAM_TOKEN = os.getenv('TELEGRAM_TOKEN')

application = Application.builder().token(TELEGRAM_TOKEN).build()

def send_message(chat_id, text):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {"chat_id": chat_id, "text": text, "parse_mode": "MarkdownV2"}
    response = requests.post(url, json=payload)
    print(response.text)

def check_auth_and_save_chat_id(auth_token):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/getUpdates"
    response = requests.get(url, params={"timeout": 10})
    updates = response.json()
    
    if not updates.get('ok') or response.status_code != 200:
        print("Telegram API error:", updates.get('description'))
        return None
    
    results = updates.get("result", [])
    message = results[-1].get('message').get('text')
    chat_id = results[-1].get('message').get('chat').get('id')
    if not message or not message.startswith("/start"):
        print("No messages with /start found")
        return None
    
    unique_token = message.split(" ", 1)[1]  # Split by the first space and take the second part
    if unique_token != auth_token:
        send_message(chat_id,"Auth token does not match. Please make sure you generated the QRCode correctly in the app.")
        print(f"Token {unique_token} does not match {auth_token}")
        return None
    
    send_message(chat_id,"Your chat ID has been registered successfully!")
    print(f"Stored chat ID {chat_id} for token {unique_token}")
    return chat_id
        

