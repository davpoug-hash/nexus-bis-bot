import os
import telebot
from flask import Flask, request

TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@bot.message_handler(commands=['start', 'prix', 'horaires'])
def handle(message):
    if message.text == '/start':
        bot.reply_to(message, "Bienvenue sur Nexus Bus 🚌\nTape /prix pour voir les prix")
    elif message.text == '/prix':
        bot.reply_to(message, "Douala - Yaoundé : 5000 FCFA\nBafoussam - Douala : 4000 FCFA")
    elif message.text == '/horaires':
        bot.reply_to(message, "Départ tous les jours 6h, 9h, 14h")

@app.route('/', methods=['POST'])
def webhook():
    json_data = request.get_json()
    update = telebot.types.Update.de_json(json_data)
    bot.process_new_updates([update])
    return "OK", 200

@app.route('/', methods=['GET'])
def index():
    return "Bot Nexus Bus en ligne !"
