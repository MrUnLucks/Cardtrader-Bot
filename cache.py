import json
import os

CACHE_FILE = '__cache.json'

cache = {
    'user_cards': {},
    'alerts': {}
}

def load_cache():
    global cache
    if not os.path.exists(CACHE_FILE) or os.path.getsize(CACHE_FILE) == 0:
        save_cache()
    with open(CACHE_FILE, 'r') as f:
        cache = json.load(f)
    return cache

def save_cache():
    with open(CACHE_FILE, 'w') as f:
        json.dump(cache, f)

def add_user_card_to_cache(card):
    card_id = str(card.get('id'))
    print('card_id:', card_id) 
    print(cache['user_cards'])
    cache['user_cards'][card_id] = card
    print('cache:', cache) 
    save_cache()

def remove_user_card_from_cache(card_id):
    if card_id in cache['user_cards']:
        del cache['user_cards'][card_id]
        save_cache()

def add_card_to_alerts(blueprint_id):
    cache['alerts'][blueprint_id] = True
    save_cache()

load_cache()