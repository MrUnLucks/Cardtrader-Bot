import asyncio
from flask import Flask, jsonify, request
from threading import Thread
from flask_cors import CORS
from telegram_bot import send_message
import psutil
import os
import time

# instantiate the app
app = Flask(__name__, static_folder='output')
app.config.from_object(__name__)

# enable CORS
CORS(app, resources={r'/*': {'origins': '*'}})

# sanity check route
@app.route('/ping', methods=['GET'])
def ping_pong():
    return jsonify('pong!')

@app.route('/send_message', methods=['POST'])
def send_message_to_bot():
    data = request.get_json()
    chat_id = data.get("chat_id")
    text = data.get("text")
    if not chat_id or not text:
        return jsonify({"error": "chat_id and text are required"}), 400

    # Send the message using the Telegram bot
    try:
        # Schedule the coroutine in the secondary thread's event loop
        future = asyncio.run_coroutine_threadsafe(send_message(chat_id, text), bot_loop)
        future.result()  # Wait for the coroutine to complete
        return jsonify({"status": "Message sent successfully!"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

def start_asyncio_loop():
    """Run an asyncio event loop in a secondary thread."""
    global bot_loop
    bot_loop = asyncio.new_event_loop()  # Create a new event loop
    asyncio.set_event_loop(bot_loop)  # Set it as the current event loop
    bot_loop.run_forever()

def monitor_resources(interval=1):
    """Monitor and print CPU and memory usage."""
    process = psutil.Process(os.getpid())  # Get the current process
    print(f"{'Time':<10}{'CPU (%)':<10}{'Memory (MB)':<15}{'RSS (MB)':<15}{'VMS (MB)':<15}")
    print("-" * 60)

    while True:
        # Get CPU usage
        cpu_usage = psutil.cpu_percent(interval=interval)

        # Get memory usage
        memory_info = process.memory_info()
        rss_memory = memory_info.rss / (1024 * 1024)  # Resident Set Size (MB)
        vms_memory = memory_info.vms / (1024 * 1024)  # Virtual Memory Size (MB)
        memory_percent = process.memory_percent()

        # Print resource usage
        print(f"{time.strftime('%H:%M:%S'):<10}{cpu_usage:<10.2f}{memory_percent:<15.2f}{rss_memory:<15.2f}{vms_memory:<15.2f}")

        # Sleep for the specified interval
        time.sleep(interval)

if __name__ == '__main__':
    thread = Thread(target=start_asyncio_loop)
    thread.daemon = True  # Ensure the thread exits when the main program exits
    thread.start()
    thread2 = Thread(target=app.run)
    thread2.daemon = True
    thread2.start()
    try:
        monitor_resources(interval=1)  # Monitor every 1 second
    except KeyboardInterrupt:
        print("\nMonitoring stopped.")
    