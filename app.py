# filepath: /d:/Repos/CardtraderBot/app.py
from flask import Flask, send_from_directory, jsonify, request
from flask_cors import CORS
import time
import threading
from cardtrader_requests import make_card_request
from cache import add_user_card_to_cache,cache,load_cache,remove_user_card_from_cache


user_card_dict = load_cache()['user_cards']

def check_cards_price(): 
    while True:
        if len(user_card_dict) == 0:
            print("No cards to check")
        else: 
            for card_id,card in user_card_dict.items():
                data_received = make_card_request(card)
                cards_array = data_received.get(str(card_id), [])
                if(cards_array.__len__() > 0):
                    first_price = cards_array[0].get('price_cents')
                    if(first_price < card.get('price')):
                        print("Price is lower than the desired price")
                else:
                    print("No data received");
        time.sleep(20)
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
    card_id = str(card.get('id'))
    user_card_dict[card_id] = card
    add_user_card_to_cache(card)
    return jsonify(user_card_dict)

@app.route('/api/getUserCards', methods=['GET'])
def get_user_cards():
    print(cache['user_cards'])
    return jsonify(cache['user_cards'])

@app.route('/api/deleteCard', methods=['POST'])
def delete_user_card():
    card_id = request.get_json().get('id')
    del user_card_dict[card_id]
    remove_user_card_from_cache(card_id)
    return jsonify(request.get_json())

# cron_thread = threading.Thread(target=check_cards_price)
# cron_thread.daemon = True
# cron_thread.start()

if __name__ == '__main__':
    app.run()