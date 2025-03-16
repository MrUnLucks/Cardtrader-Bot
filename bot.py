from telegram.ext import Application, CommandHandler, ContextTypes
from telegram import Update
import os
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_TOKEN = os.getenv('TELEGRAM_TOKEN')

telegram_app = Application.builder().token(TELEGRAM_TOKEN).build()
async def send_message(chat_id, text):
    await telegram_app.bot.send_message(chat_id=chat_id, text=text)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if context.args:
        unique_token = context.args[0]
        chat_id = update.effective_chat.id

        await update.message.reply_text("Your chat ID has been registered successfully!")
        print(f"Stored chat ID {chat_id} for token {unique_token}")
    else:
        await update.message.reply_text("Welcome! Please scan the QR code to register your chat ID.")
        
def start_asyncio_loop():
    global bot_loop
    bot_loop = asyncio.new_event_loop()  # Create a new event loop
    asyncio.set_event_loop(bot_loop)  # Set it as the current event loop
    bot_loop.run_forever()
        
def main():
    telegram_app.add_handler(CommandHandler("start", start))
    try:
        future = asyncio.run_coroutine_threadsafe(send_message(chat_id, text), bot_loop)
        future.result()  # Wait for the coroutine to complete
        print('Message sent successfully')
    except Exception as e:
        print(e)

# async def config(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
#     try:
#         await update.effective_message.reply_text(update.effective_user.id)
#     except (IndexError, ValueError):
#         await update.effective_message.reply_text("Error! Please try again.")

# async def send_message_to_user(bot, user_id, message):
#     """Send a message to a specific user."""
#     try:
#         await bot.send_message(chat_id=user_id, text=message)
#     except Exception as e:
#         print(f"Failed to send message to {user_id}: {e}")

# def main() -> None:
#     application = Application.builder().token(TELEGRAM_TOKEN).build()
#     application.add_handler(CommandHandler("set", send_message_to_user))
#     application.add_handler(CommandHandler("start", config))
#     application.run_polling(allowed_updates=Update.ALL_TYPES)

# if __name__ == "__main__":
#     main()
