from telegram.ext import Application, CommandHandler, ContextTypes
from telegram import Update
import os
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_TOKEN = os.getenv('TELEGRAM_TOKEN')

telegram_app = Application.builder().token(TELEGRAM_TOKEN).build()
async def send_message(chat_id, text):
    await telegram_app.bot.send_message(chat_id=chat_id, text=text)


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
