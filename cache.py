import json
import os

CACHE_FILE = '__cache.json'

default_cache = {
    'user_cards': {},
    'alerts': set(),
    'chat_id': '',
    'auth_token': ''
}

def load_cache():
    if not os.path.exists(CACHE_FILE) or os.path.getsize(CACHE_FILE) == 0:
        save_cache(default_cache)
    with open(CACHE_FILE, 'r') as f:
        cache = json.load(f)
        # Convert alerts back to a set
        cache['alerts'] = set(cache.get('alerts', []))
        return cache

def save_cache(data):
    data_to_save = {**data, 'alerts': list(data['alerts'])}
    with open(CACHE_FILE, 'w') as f:
        json.dump(data_to_save, f)

def update_user_cards_dict_cache(user_cards_dict):
    cache_file = load_cache()
    # Merge the old cache with the updated user_cards_dict
    new_cache_file = {**cache_file, 'user_cards': user_cards_dict}
    save_cache(new_cache_file)

def update_alerts_cache(alert):
    cache_file = load_cache()
    # Update the 'alerts' dictionary in place
    cache_file['alerts'].update({alert})
    # Merge the old cache with the updated user_cards_dict
    save_cache(cache_file)
    
def update_chat_id_cache(chat_id):
    cache_file = load_cache()
    # Merge the old cache with the updated user_cards_dict
    new_cache_file = {**cache_file, 'chat_id': chat_id}
    save_cache(new_cache_file)

def update_auth_token_cache(auth_token):
    cache_file = load_cache()
    # Merge the old cache with the updated user_cards_dict
    new_cache_file = {**cache_file, 'auth_token': auth_token}
    save_cache(new_cache_file)

load_cache()