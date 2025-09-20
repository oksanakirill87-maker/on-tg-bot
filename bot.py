import telebot
import json
import random
import os

# 🔑 Токен берём из переменной окружения BOT_TOKEN
TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
    raise ValueError("❌ Не найден BOT_TOKEN. Добавь его в Render → Environment.")

bot = telebot.TeleBot(TOKEN)

# Загружаем колоду
with open("deck.json", "r", encoding="utf-8") as f:
    deck = json.load(f)

# Главное меню
main_menu = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
main_menu.add("🎴 Случайная карта")
main_menu.add("🔢 Ввести номер карты")
main_menu.add("🔮 Расклад (3 карты)")
main_menu.add("✅/❌ Да-Нет")

# /start
@bot.message_handler(commands=["start"])
def start_handler(message):
    bot.send_message(
        message.chat.id,
        "✨ Привет! Я *Таро-бот* 🔮\n\n"
        "Я помогу вытянуть карту, сделать расклад или ответить на вопрос.\n\n"
        "Выбери действие из меню ниже:",
        reply_markup=main_menu,
        parse_mode="Markdown"
    )

# 🎴 Случайная карта
@bot.message_handler(func=lambda m: m.text == "🎴 Случайная карта")
def random_card(message):
    card = random.choice(deck)
    send_card(message.chat.id, card)

# 🔢 Ввести номер карты
@bot.message_handler(func=lambda m: m.text == "🔢 Ввести номер карты")
def ask_card_number(message):
    bot.send_message(message.chat.id, f"Введите номер карты (от 1 до {len(deck)}):")

@bot.message_handler(func=lambda m: m.text.isdigit())
def card_by_number(message):
    num = int(message.text)
    if 1 <= num <= len(deck):
        card = deck[num - 1]
        send_card(message.chat.id, card)
    else:
        bot.send_message(message.chat.id, "❌ Нет карты с таким номером.")

# 🔮 Расклад (3 карты)
@bot.message_handler(func=lambda m: m.text == "🔮 Расклад (3 карты)")
def spread(message):
    cards = random.sample(deck, 3)
    positions = ["Прошлое", "Настоящее", "Будущее"]
    for pos, card in zip(positions, cards):
        send_card(message.chat.id, card, title=pos)

# ✅/❌ Да-Нет
@bot.message_handler(func=lambda m: m.text == "✅/❌ Да-Нет")
def yes_no(message):
    card = random.choice(deck)
    answer = random.choice(["✅ Да", "❌ Нет"])
    send_card(message.chat.id, card, title=f"Ответ: {answer}")

# 📌 Универсальная функция отправки карты
def send_card(chat_id, card, title=None):
    name = card["name"]
    upright = card["upright_full"]
    reversed_meaning = card["reversed_full"]
    image_path = card["image"]

    meaning = random.choice([
        f"✨ Прямое значение:\n{upright}",
        f"🔄 Перевернутое значение:\n{reversed_meaning}"
    ])

    caption = f"*{title + ' — ' if title else ''}{name}*\n\n{meaning}"

    try:
        if os.path.exists(image_path):
            with open(image_path, "rb") as photo:
                bot.send_photo(chat_id, photo, caption=caption, parse_mode="Markdown")
        else:
            bot.send_message(chat_id, caption + "\n\n⚠️ (Картинка не найдена)")
    except Exception as e:
        bot.send_message(chat_id, caption + f"\n\n⚠️ Ошибка: {e}")

# 🔄 Запуск бота
if __name__ == "__main__":
    print("✅ Бот запущен. Нажми Ctrl+C для остановки.")
    bot.infinity_polling()
