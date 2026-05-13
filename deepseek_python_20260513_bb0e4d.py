import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = "8903377158:AAG25aI5nZ4jia3X2SM69kmShEUY3RqWN20"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start_message(message):
    keyboard = InlineKeyboardMarkup(row_width=2)
    btn_order = InlineKeyboardButton("ЗАКАЗАТЬ ЭДИТ", callback_data="order")
    btn_price = InlineKeyboardButton("ПРАЙС", callback_data="price")
    btn_works = InlineKeyboardButton("РАБОТЫ", callback_data="works")
    btn_learn = InlineKeyboardButton("ОБУЧЕНИЕ", callback_data="learn")
    keyboard.add(btn_order, btn_price, btn_works, btn_learn)

    text = """🎥 Добро пожаловать в студию видеомонтажа! 🎥

✨ Я делаю качественные эдиты для:
• TikTok
• Instagram

🔥 Почему выбирают меня?
✅ Быстрая работа
✅ Доступные цены
✅ Индивидуальный подход
✅ Я делаю эдиты по типу км, фильм, манга, машинки

👇 Выберите действие ниже:"""

    bot.send_message(message.chat.id, text, reply_markup=keyboard)

@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):
    if call.data == "order":
        bot.send_message(call.message.chat.id, "📩 Для заказа эдита свяжитесь со мной:\n\n👤 @qoeso\n\n✨ Жду ваших идей!")
    elif call.data == "price":
        bot.send_message(call.message.chat.id, "💵 Наш прайс-лист:\n\nhttps://t.me/+jV-CZu0caFkzNGQy")
    elif call.data == "works":
        bot.send_message(call.message.chat.id, "🎬 Посмотреть наши работы можно здесь:\n\nhttps://t.me/+zMuK0Hzs_HdjZDYy\n\n⭐ Оцените качество!")
    elif call.data == "learn":
        bot.send_message(call.message.chat.id, "обучения км эдитов и тп\n\nhttps://t.me/+J4p0s6I9jtwzZjIy")

    bot.answer_callback_query(call.id)

if __name__ == "__main__":
    bot.infinity_polling()