from flask import Flask, send_from_directory, jsonify, request, send_file
from flask_cors import CORS
from apscheduler.schedulers.background import BackgroundScheduler
from threading import Lock
from cache import load_cache,update_user_cards_dict_cache
from cards_check import check_cards_price
from generate_qr_code import generate_qr_code
import os

user_card_dict = load_cache()['user_cards']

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
def get_image():
    image_path = "qrcode.png"
    if not os.path.exists(image_path):
        generate_qr_code('CardTraderScannerBot')
    try:
        return send_file(image_path, mimetype='image/png')
    except Exception as e:
        return jsonify({"error": str(e)}), 500

job_lock = Lock()
def check_cards_price_job():
    if job_lock.locked():
        print("Previous job is still running, skipping this execution.")
        return
    with job_lock:
        check_cards_price(user_card_dict)

scheduler = BackgroundScheduler()
# scheduler.add_job(func=check_cards_price_job, trigger="interval", seconds=5)
scheduler.start()

if __name__ == '__main__':
    try:
        app.run()
    except (KeyboardInterrupt, SystemExit):
        scheduler.shutdown()