from telebot import TeleBot
from os import getenv
from dotenv import load_dotenv

import bot_handlers

load_dotenv("token.env")
token = getenv("TOKEN")
bot = TeleBot(token)

bot_handlers.register(bot)

if __name__ == "__main__":
    bot.infinity_polling()
