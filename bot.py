import os
import random
import telebot
from flask import Flask
import threading

TOKEN = os.environ.get("TOKEN")
bot = telebot.TeleBot(TOKEN)

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot la ap mache!"

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Bonjou! Bot Signal Frajil la aktive. Ekri /signal pou jwenn yon signal.")

@bot.message_handler(commands=['signal'])
def signal(message):
    pe = ["EUR/USD", "GBP/USD", "USD/JPY", "AUD/USD", "EUR/GBP"]
    direksyon = random.choice(["CALL", "PUT"])
    p = random.choice(pe)
    bot.reply_to(message, f"SIGNAL POCKET OPTION\n\nPe: {p}\nDireksyon: {direksyon}\nTan: 1 minit")

def run_bot():
    print("Bot la ap mache...")
    bot.polling(none_stop=True)

threading.Thread(target=run_bot).start()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
