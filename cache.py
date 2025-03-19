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

def update_cache(key, value, merge=False):
    """
    Updates a specific key in the cache.

    Args:
        key (str): The key in the cache to update.
        value: The new value to set for the key.
        merge (bool): If True, merge the value with the existing value (for sets or dicts).
    """
    cache_file = load_cache()
    
    if merge and isinstance(cache_file.get(key), (set, dict)):
        # Merge the value with the existing value
        if isinstance(cache_file[key], set):
            cache_file[key].update(value)
        elif isinstance(cache_file[key], dict):
            cache_file[key].update(value)
    else:
        # Overwrite the key with the new value
        cache_file[key] = value
    
    save_cache(cache_file)

load_cache()