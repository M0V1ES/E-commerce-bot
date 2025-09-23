from telebot import types, TeleBot
import database
from utils import extract_category_id, format_products


def register(bot: TeleBot):
    @bot.message_handler(commands=["start"])
    def start(message):
        markup = types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
        button = types.KeyboardButton("Категории")
        markup.add(button)
        bot.send_message(
            chat_id=message.chat.id,
            text="Привет, я бот для продаж!",
            reply_markup=markup,
        )

    @bot.message_handler(content_types=["text"])
    def handle_text(message):
        if message.text == "Категории":
            categories = database.get_categories()
            if not categories:
                bot.send_message(chat_id=message.chat.id, text="Категории отсутствуют.")
                return

            markup = types.InlineKeyboardMarkup(row_width=2)
            buttons = [
                types.InlineKeyboardButton(
                    text=category[1], callback_data=f"category:{category[0]}"
                )
                for category in categories
            ]
            markup.add(*buttons)
            bot.send_message(
                chat_id=message.chat.id,
                text="Существующие категории:",
                reply_markup=markup,
            )

    @bot.callback_query_handler(func=lambda call: "category:" in call.data)
    def handle_category(call):
        category_id = extract_category_id(call.data)
        if category_id is None:
            bot.send_message(call.message.chat.id, "Ошибка: неверный формат категории.")
            return
        products = database.get_products_from_category(category_id)
        bot.send_message(call.message.chat.id, format_products(products))
