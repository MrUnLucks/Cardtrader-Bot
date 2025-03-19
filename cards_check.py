from cardtrader_requests import make_card_request
import json
from telegram_bot import send_message
from cache import load_cache,update_alerts_cache
import requests
from dotenv import load_dotenv
import os

load_dotenv()
CARDTRADER_API_KEY = os.getenv('CARDTRADER_API_KEY')

headers = {
        "Authorization": f"Bearer {CARDTRADER_API_KEY}",
        "Content-Type": "application/json"
    }

def make_card_request(card):
    return requests.get(f"https://api.cardtrader.com/api/v2/marketplace/products?blueprint_id={card.get('id')}", headers=headers).json()

alerts_set = set()

def initialize_alerts():
    global alerts_set
    cache = load_cache()
    alerts_set = cache['alerts']

async def check_cards_price(user_card_dict, chat_id):
    global alerts_set
    for card_id,card in user_card_dict.items():
        data_received = make_card_request(card)
        cards_array = data_received.get(str(card_id), [])
        if(cards_array.__len__() < 0):
            return  print("No data received")
        for possible_card in cards_array:
            possible_price_cents = possible_card.get('price_cents')
            user_card_price = int(card.get('price', 0))
            if possible_price_cents < user_card_price:
                if possible_card['user']['can_sell_sealed_with_ct_zero'] or possible_card['user']['can_sell_via_hub']:
                    card_id = possible_card.get('id')
                    if card_id not in alerts_set:  # Check if the alert is new
                        print(possible_card.get('name_en'), card_id, possible_card.get('price_cents'))
                        alerts_set.add(card_id)  # Add to in-memory alerts
                        update_alerts_cache(card_id)  # Update the cache
                        return await send_message(chat_id, json.dumps(possible_card))
    return None        
