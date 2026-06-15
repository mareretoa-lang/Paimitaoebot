import os, time, requests
from telegram import Bot

TOKEN = os.environ.get("TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")
bot = Bot(token=TOKEN)

while True:
    p = requests.get("https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT").json()['price']
    bot.send_message(chat_id=CHAT_ID, text=f"💥paimitaoebot💥\nPrix BTC : {p} $ USD")
    time.sleep(3600)
