import os
import threading
from flask import Flask
import telegram_casino_bot  # this imports your bot file

app = Flask(name)

@app.route('/')
def home():
    return "Bot is running!"

def run_bot():
    telegram_casino_bot.bot.infinity_polling()

if name == "main":
    # Run bot in background thread
    threading.Thread(target=run_bot).start()
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)