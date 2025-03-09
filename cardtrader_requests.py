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
