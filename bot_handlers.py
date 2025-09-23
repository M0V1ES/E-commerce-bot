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
        if not products:
            bot.send_message(chat_id=call.message.chat.id, text="Продукты отсутствуют.")
            return

        markup = types.InlineKeyboardMarkup(row_width=2)
        buttons = [
            types.InlineKeyboardButton(
                text=product[1], callback_data=f"product:{product[0]}"
            )
            for product in products
        ]
        markup.add(*buttons)
        bot.send_message(
            chat_id=call.message.chat.id,
            text="Существующие продукты в категории:",
            reply_markup=markup,
        )

    @bot.callback_query_handler(func=lambda call: "product:" in call.data)
    def handle_category(call):
        product_id = extract_category_id(call.data)
        print(product_id)
        product = database.get_detail_product(product_id)
        name = product[1]
        description = product[3]
        price = product[4]
        photo = product[5]
        if not product:
            bot.send_message(chat_id=call.message.chat.id, text="Продукт не существует")
            return
        with open(photo, "rb") as photo:
            bot.send_photo(
                photo=photo,
                chat_id=call.message.chat.id,
                caption=f"Название: {name},\n"
                f"Описание: {description},\n"
                f"Стоимость: {price}\n",
            )
