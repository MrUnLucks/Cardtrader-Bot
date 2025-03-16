from flask import Flask, send_from_directory, jsonify, request, send_file
from flask_cors import CORS
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from threading import Lock
from cache import load_cache,update_user_cards_dict_cache,update_chat_id_cache,update_auth_token_cache
from cards_check import check_cards_price,initialize_alerts
from generate_qr_code import generate_qr_code
import os
from threading import Thread
from telegram_bot import start_asyncio_telegram_loop
import asyncio

QR_CODE_PATH = "qrcode.png"

cache = load_cache()
user_card_dict = cache['user_cards']
chat_id = cache['chat_id']
auth_token = cache['auth_token']
initialize_alerts()

# instantiate the app
app = Flask(__name__, static_folder='output')
app.config.from_object(__name__)

# enable CORS
CORS(app, resources={r'/*': {'origins': '*'}})

# sanity check route
@app.route('/ping', methods=['GET'])
def ping_pong():
    return jsonify('pong!')

@app.route('/')
def serve_index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    return send_from_directory(app.static_folder, path)

@app.route('/api/updateUserCard', methods=['POST'])
def update_user_card():
    card = request.get_json()
    user_card_dict[str(card.get('id'))] = card
    update_user_cards_dict_cache(user_card_dict)
    return jsonify(user_card_dict)

@app.route('/api/getUserCards', methods=['GET'])
def get_user_cards():
    return jsonify(user_card_dict)

@app.route('/api/deleteCard', methods=['POST'])
def delete_user_card():
    card = request.get_json()
    card_id = str(card.get('id'))
    if user_card_dict[card_id] is not None:
        del user_card_dict[card_id]
    update_user_cards_dict_cache(user_card_dict)
    return jsonify(user_card_dict)

@app.route('/api/generateQrCode', methods=['GET'])
def get_qr_code():
    global auth_token
    if auth_token == '' and os.path.exists(QR_CODE_PATH):
        os.remove(QR_CODE_PATH)
    if not os.path.exists(QR_CODE_PATH):
        auth_token = generate_qr_code()
        update_auth_token_cache(auth_token)
    try:
        return send_file(QR_CODE_PATH, mimetype='image/png')
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/internal/register_token', methods=['POST'])
def register_token():
    global chat_id, auth_token
    data = request.get_json()
    if not data or "chat_id" not in data or "token" not in data:
        return jsonify({"error": "Invalid data"}), 400
    
    chat_id = data["chat_id"]
    update_chat_id_cache(chat_id)
    token = data["token"]
    if token == auth_token:
        return jsonify({"message": "User registered successfully"}), 200
    return jsonify({"error": "Invalid token"}), 400

job_lock = Lock()
async def check_cards_price_job():
    if chat_id == '':
        return print('Job chat_id is None')
    if len(user_card_dict) == 0:
        print('No cards to check')
    if job_lock.locked():
        return print("Previous job is still running, skipping this execution.")
    with job_lock:
        await check_cards_price(user_card_dict, chat_id)

scheduler = AsyncIOScheduler()
scheduler.add_job(func=check_cards_price_job, trigger="interval", seconds=5)

if __name__ == '__main__':
    async def main():
        # Start the Telegram bot
        telegram_thread = Thread(target=start_asyncio_telegram_loop)
        telegram_thread.daemon = True
        telegram_thread.start()

        # Start the AsyncIOScheduler
        scheduler.start()

        # Run the Flask app in an asyncio-compatible way
        from hypercorn.asyncio import serve
        from hypercorn.config import Config

        config = Config()
        config.bind = ["0.0.0.0:5000"]  # Adjust the host and port as needed
        await serve(app, config)

    # Use asyncio.run to start the main coroutine
    asyncio.run(main())