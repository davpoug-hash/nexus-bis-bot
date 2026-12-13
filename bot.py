import telebot

# ICI TU METS TON TOKEN - Remplace le texte entre les guillemets
TOKEN="9110520990:AAFBMPybK8iWKLx6QF1O-_4a1uddE6MF95M"
bot = telebot.TeleBot(TOKEN)

# Message quand on envoie /start
@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, """Salut, bienvenue chez Nexus Bus 👋
Je suis le bot de Nexus Bus, je travaille même quand le patron dort.

Tape :
/prix - Pour voir les prix des sites
/formation - Pour voir la formation
/article - Pour lire mon article sur les bots
/contact - Pour parler à un humain""")

# Message /prix
@bot.message_handler(commands=['prix'])
def prix(message):
    bot.reply_to(message, """Voici mes prix Nexus Bus :
✅ Site simple (1 page) : 20.000F
✅ Site boutique : 50.000F
✅ Bot Telegram pour ta boutique : 30.000F

Pour commander, tape /contact""")

# Message /formation
@bot.message_handler(commands=['formation'])
def formation(message):
    bot.reply_to(message, """Formation Nexus Bus : 7 jours pour créer ton site avec ton téléphone, sans ordinateur.
Prix : 5.000F
Tu apprends : créer un site, le mettre en ligne, trouver des clients.
Pour t'inscrire, tape /contact""")

# Message /article
@bot.message_handler(commands=['article'])
def article(message):
    bot.reply_to(message, """Tu veux savoir comment gagner de l'argent en CREANT des bots, pas en CLIQUANT dessus ?
Lis mon article ici : https://nexusbus.vercel.app

95% des gens ne savent pas ça. Tu vas faire partie des 5%.""")

# Message /contact
@bot.message_handler(commands=['contact'])
def contact(message):
    bot.reply_to(message, """Pour me parler directement, écris-moi sur WhatsApp : 699243645
Dis-moi juste "Salut Nexus Bus, je viens de ton bot" et je te réponds.""")

# Si quelqu'un écrit "bonjour" ou "salut" sans commande, le bot répond quand même
@bot.message_handler(func=lambda message: True)
def reponse_auto(message):
    texte = message.text.lower()
    if "bonjour" in texte or "salut" in texte or "hello" in texte:
        bot.reply_to(message, "Salut ! Bienvenue chez Nexus Bus. Tape /start pour voir ce que je peux faire pour toi.")
    elif "prix" in texte or "combien" in texte or "coute" in texte:
        bot.reply_to(message, "Tu veux les prix ? Tape /prix, je te montre tout.")
    else:
        bot.reply_to(message, "Je n'ai pas compris. Tape /start pour voir les options.")

print("Bot Nexus Bus en ligne...")
bot.polling()
