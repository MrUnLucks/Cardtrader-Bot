from cardtrader_requests import make_card_request
import json
from bot import send_message

def check_cards_price(user_card_dict, chat_id):
    if len(user_card_dict) == 0 or chat_id == '' or chat_id is None:
        return print("No cards to check")
    for card_id,card in user_card_dict.items():
        data_received = make_card_request(card)
        cards_array = data_received.get(str(card_id), [])
        print(chat_id)
        if(cards_array.__len__() < 0):
            return  print("No data received")
        for possible_card in cards_array:
            possible_price_cents = possible_card.get('price_cents')
            user_card_price = int(card.get('price', 0))
            if possible_price_cents < user_card_price:
                if possible_card['user']['can_sell_sealed_with_ct_zero'] or possible_card['user']['can_sell_via_hub']:
                    print(possible_card.get('name_en'),possible_card.get('id'),possible_card.get('price_cents'))
                    send_message(chat_id, json.dumps(possible_card))
    return None        
