from cardtrader_requests import make_card_request

def check_cards_price(user_card_dict):
    if len(user_card_dict) == 0:
        return print("No cards to check")
    for card_id,card in user_card_dict.items():
        data_received = make_card_request(card)
        cards_array = data_received.get(str(card_id), [])
        if(cards_array.__len__() < 0):
            return  print("No data received")
        first_price = cards_array[0].get('price_cents')
        if(first_price < card.get('price')):
            print("Price is lower than the desired price")
