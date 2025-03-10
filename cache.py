import json
import os

CACHE_FILE = '__cache.json'

cache = {}

def load_cache():
    global cache
    if os.path.exists(CACHE_FILE) and os.path.getsize(CACHE_FILE) > 0:
        with open(CACHE_FILE, 'r') as f:
            cache = json.load(f)
    print(cache)
    return cache

def save_cache():
    with open(CACHE_FILE, 'w') as f:
        json.dump(cache, f)

def add_user_card_to_cache(card):
    card_id = str(card.get('id'))
    if 'user_cards' not in cache:
        cache['user_cards'] = {}
    # if card_id in cache['user_cards']:
    #     print(cache['user_cards'][card_id])
    cache['user_cards'][card_id] = card
    save_cache()

def remove_user_card_from_cache(card_id):
    if 'user_cards' in cache and card_id in cache['user_cards']:
        del cache['user_cards'][card_id]
        save_cache()


load_cache()