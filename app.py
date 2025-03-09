# filepath: /d:/Repos/CardtraderBot/app.py
from flask import Flask, send_from_directory, jsonify, request
from flask_cors import CORS
from pathlib import Path
import time
#module imports
import requests
from dotenv import load_dotenv
import os
#cardtrader api boilerplate
load_dotenv()
CARDTRADER_API_KEY = os.getenv('CARDTRADER_API_KEY')
headers = {
        "Authorization": f"Bearer {CARDTRADER_API_KEY}",
        "Content-Type": "application/json"
    }
def make_card_request(card):
    # print("Submitted card", card)
    return requests.get(f"https://api.cardtrader.com/api/v2/marketplace/products?blueprint_id={card.get('id')}", headers=headers).json()

user_card_list = []

def start_cron(): 
    while True:
        if(user_card_list.__len__() == 0):
            print("No cards to check")
        else: 
            for card in user_card_list:
                data_received = make_card_request(card)
                cards_array = data_received.get(str(card.get('id')), [])
                if(cards_array.__len__() > 0):
                    first_price = cards_array[0].get('price_cents')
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
    data = request.get_json()
    user_card_list.append(data)
    start_cron()
    return jsonify(data)

if __name__ == '__main__':
    app.run()