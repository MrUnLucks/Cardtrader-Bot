import qrcode
import uuid
from dotenv import load_dotenv
import os 

load_dotenv()

TELEGRAM_BOT_USERNAME = os.getenv('TELEGRAM_BOT_USERNAME')

def generate_qr_code():
    # Generate a unique token for the user
    unique_token = str(uuid.uuid4())
    print('generating qr code...')

    # Create the deep link to your bot
    deep_link = f"https://t.me/{TELEGRAM_BOT_USERNAME}?start={unique_token}"

    # Generate the QR code
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(deep_link)
    qr.make(fit=True)

    # Save the QR code as an image
    img = qr.make_image(fill="black", back_color="white")
    img.save(f"qrcode.png")

    print(f"QR code generated for deep link: {deep_link}")
    return unique_token