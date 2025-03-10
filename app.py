# filepath: /d:/Repos/CardtraderBot/app.py
from flask import Flask, send_from_directory, jsonify, request
from flask_cors import CORS
import time
import threading
from cardtrader_requests import make_card_request
from cache import add_user_card_to_cache

user_card_dict = {}

def start_cron(): 
    while True:
        if len(user_card_dict) == 0:
            print("No cards to check")
        else: 
            for card_id,card in user_card_dict.items():
                data_received = make_card_request(card)
                cards_array = data_received.get(str(card_id), [])
                if(cards_array.__len__() > 0):
                    first_price = cards_array[0].get('price_cents')
                    print(card.get('price'))
                    print(first_price)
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

@app.route('/api/submitCard', methods=['POST'])
def submit_card():
    card = request.get_json()
    card_id = card.get('id')
    user_card_dict[card_id] = card
    add_user_card_to_cache(card)
    return jsonify(card)

# cron_thread = threading.Thread(target=start_cron)
# cron_thread.daemon = True
# cron_thread.start()

if __name__ == '__main__':
    app.run()