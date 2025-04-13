from telegram_bot import send_message
from cache import load_cache,update_cache
import requests
from dotenv import load_dotenv
import os
import time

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

CONDITION_PRIORITY = [
    "Any Condition",  # Lowest priority
    "Poor",
    "Played",
    "Moderately Played",
    "Slightly Played",
    "Near Mint"  # Highest priority
]
    
def check_condition(card_condition, user_condition):
    if user_condition == "Any Condition":
        return True  # Always acceptable if the user selects "Any Condition"
    
    card_priority = CONDITION_PRIORITY.index(card_condition)
    user_priority = CONDITION_PRIORITY.index(user_condition)
    
    # Check if the card's condition is "better or equal" to the user's condition
    return card_priority >= user_priority

def check_language(card_language, user_language):
    if user_language == "any":
        return True
    return card_language == user_language

def add_card_to_cache(card_id):
    alerts_set.add(card_id)
    update_cache('alerts', {card_id}, merge=True)

def check_cards_price(user_card_dict, chat_id):
    global alerts_set
    for card_id, card in user_card_dict.items():
        card_counter = 0
        is_multiple_card_message_sent = False
        if not card.get('is_active'):
            continue
        data_received = make_card_request(card)
        cards_array = data_received.get(str(card_id), [])
        print(alerts_set)
        if len(cards_array) <= 0:
            print("No data received")
            continue  # Skip to the next card if no data is received
        for possible_card in cards_array:
            possible_card_price_cents = possible_card.get('price_cents')
            possible_card_condition = possible_card.get('properties_hash').get('condition')
            possible_card_language = possible_card.get('properties_hash').get('mtg_language')
            user_card_condition = card.get('condition')
            user_card_language = card.get('language')
            user_card_price = int(card.get('price', 0))
            if card_id in alerts_set:  # Skip if the alert already exists
                continue
            if possible_card_price_cents >= user_card_price:
                continue  # Skip to the next card if the price is not lower
            if not (possible_card['user']['can_sell_sealed_with_ct_zero'] or possible_card['user']['can_sell_via_hub']):
                continue  # Skip to the next card if the user cannot sell
            if not check_condition(possible_card_condition, user_card_condition):
                continue
            if not check_language(possible_card_language, user_card_language):
                continue
            possible_card_id = possible_card.get('id')
            if is_multiple_card_message_sent:
                add_card_to_cache(possible_card_id)
                continue
            if (card_counter > 1):
                try:
                    send_message(chat_id, f"Multiple cards found for {card.get('name')}\n [Click to see them all]({card.get('link_url')})")
                    is_multiple_card_message_sent = True  # Set the flag to avoid sending more messages
                except Exception as e:
                    print(f"\033[91mError; Can't send Telegram message: {e}\033[0m")
                continue 
            formatted_user_card_price = f"{user_card_price / 100:.2f}".replace(".", ",")
            formatted_possible_card_price = f"{possible_card_price_cents / 100:.2f}".replace(".", ",")
            try:
                card_counter = card_counter + 1
                message = (
                    f"*Found a card\\!*\n"
                    f"**{card.get('name')}**\n"
                    f"💰 Your Price: *{formatted_user_card_price}€*\n"
                    f"🔻 Found Price: *{formatted_possible_card_price}€*\n"
                    f"[Click here to view the card]({card.get('link_url')})"
                )
                send_message(chat_id, message)
                add_card_to_cache(possible_card_id)
            except:
                print("\033[91mError; Can\'t send Telegram message or write alert in cache!\033[0m")
                continue #TODO: error handling
    return None #TODO: error handling
