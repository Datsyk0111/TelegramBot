import telebot
from telebot import types
import random

TOKEN = "8377681564:AAFHJsIP-DMc2UpzZtqAxXWce4F36VPYNgM"     # ← ВСТАВЬ СВОЙ
CHANNEL = "@dattsyk"      # ← Канал

bot = telebot.TeleBot(TOKEN)

# ---------- ПРОВЕРКА ПОДПИСКИ ----------
def is_subscribed(user_id):
    try:
        status = bot.get_chat_member(CHANNEL, user_id).status
        return status in ("member", "administrator", "creator")
    except:
        return False

# ---------- СТАРТ ----------
@bot.message_handler(commands=['start'])
def start(message):
    if not is_subscribed(message.from_user.id):
        send_sub_menu(message.chat.id)
    else:
        main_menu(message.chat.id)

# ---------- МЕНЮ ПОДПИСКИ ----------
def send_sub_menu(chat_id):
    markup = types.InlineKeyboardMarkup()
    btn_sub = types.InlineKeyboardButton("✅ Подписаться", url="https://t.me/dattsyk")
    btn_check = types.InlineKeyboardButton("🔍 Проверить подписку", callback_data="check_sub")
    markup.add(btn_sub)
    markup.add(btn_check)

    bot.send_message(chat_id,
                     "👋 Привет!\nЧтобы пользоваться ботом, нужно подписаться на канал:",
                     reply_markup=markup)

# ---------- КНОПКА 'Проверить подписку' ----------
@bot.callback_query_handler(func=lambda call: call.data == "check_sub")
def check_sub(call):
    if is_subscribed(call.from_user.id):
        main_menu(call.message.chat.id)
    else:
        bot.send_message(call.message.chat.id, "❌ Ты не подписался. Без подписки бот не работает.")

# ---------- ГЛАВНОЕ МЕНЮ ----------
def main_menu(chat_id):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("🪙 Орёл или Решка")
    btn2 = types.KeyboardButton("🎁 Функция 2 (скоро)")
    btn3 = types.KeyboardButton("⚙️ Функция 3 (скоро)")
    markup.add(btn1)
    markup.add(btn2)
    markup.add(btn3)
    bot.send_message(chat_id, "✅ Доступ открыт! Выбирай:", reply_markup=markup)

# ---------- ОБРАБОТКА ТЕКСТОВЫХ КНОПОК ----------
@bot.message_handler(content_types=['text'])
def handle_text(message):
    # Проверяем подписку КАЖДЫЙ раз
    if not is_subscribed(message.from_user.id):
        send_sub_menu(message.chat.id)
        return

    if message.text == "🪙 Орёл или Решка":
        coin_flip(message)

# ---------- ОРЁЛ / РЕШКА С АНИМАЦИЕЙ ----------
def coin_flip(message):
    bot.send_animation(
        message.chat.id,
        "https://media.tenor.com/12F2Gd2ca18AAAAC/coin-flip.gif"
    )
    result = random.choice(["ОРЁЛ 🦅", "РЕШКА 💰"])
    bot.send_message(message.chat.id, f"Выпало: {result}", parse_mode="Markdown")

bot.polling(none_stop=True)