import telebot
import time

BOT_TOKEN = "8328780934:AAHFT2XCcux_ZN2NGQwbPmeKVIs49XkEuJ0"

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Bot is online and running 24/7!")

while True:
    try:
        bot.polling(non_stop=True)
    except:
        time.sleep(3)
