import telebot
from telebot import types
import random
import time
import threading

TOKEN = "8637052322:AAF-uVFKnR5ykHQS2rrBj5KMlsD6tfv8fWc"
bot = telebot.TeleBot(TOKEN)

# 👥 қолданушылар
users = {}

# 🌍 тілдер
texts = {
    "kz": {
        "menu": "Таңдаңыз:",
        "ayat": "📖 Аят",
        "nashid": "🎧 Нашид",
        "qiraat": "🎙 Қираат",
        "movie": "🎥 Кино",
        "photo": "🖼 Сурет"
    },
    "ru": {
        "menu": "Выберите:",
        "ayat": "📖 Аят",
        "nashid": "🎧 Нашид",
        "qiraat": "🎙 Кираат",
        "movie": "🎥 Фильм",
        "photo": "🖼 Фото"
    },
    "uz": {
        "menu": "Tanlang:",
        "ayat": "📖 Oyat",
        "nashid": "🎧 Nashid",
        "qiraat": "🎙 Qiroat",
        "movie": "🎥 Kino",
        "photo": "🖼 Rasm"
    }
}

# 📖 аяттар
ayatlar = [
    "Алланы еске алумен жүректер тынышталады (13:28)",
    "Расында, Алла сабыр етушілермен бірге (2:153)",
    "Кім Аллаға тәуекел етсе, Ол оған жеткілікті (65:3)"
]

# 🎧 нашид
nashidter = ["nashid1.mp3", "nashid2.mp3"]

# 🎙 қираат (аудио файлдар)
qiraat = ["quran1.mp3", "quran2.mp3"]

# 🎥 кинолар
movies = [
    "The Message (1976) — https://youtu.be/xxxxxxxx",
    "Omar Series — https://youtu.be/xxxxxxxx",
    "Kingdom of Heaven — https://youtu.be/xxxxxxxx"
]

# 🖼 сурет
photo = "https://i.imgur.com/3ZQ3Z4k.jpg"

# 🚀 START
@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("🇰🇿 Қазақша", "🇷🇺 Русский", "🇺🇿 O'zbek")

    bot.send_message(message.chat.id, "Тілді таңдаңыз / Выберите язык", reply_markup=markup)

# 🌍 тіл таңдау
@bot.message_handler(func=lambda m: m.text in ["🇰🇿 Қазақша","🇷🇺 Русский","🇺🇿 O'zbek"])
def set_lang(message):
    if "🇰🇿" in message.text:
        users[message.chat.id] = "kz"
    elif "🇷🇺" in message.text:
        users[message.chat.id] = "ru"
    else:
        users[message.chat.id] = "uz"

    show_menu(message.chat.id)

# 📱 меню
def show_menu(chat_id):
    lang = users.get(chat_id, "kz")
    t = texts[lang]

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(t["ayat"], t["nashid"])
    markup.add(t["qiraat"], t["movie"])
    markup.add(t["photo"])

    bot.send_message(chat_id, t["menu"], reply_markup=markup)

# 📌 кнопка логика
@bot.message_handler(func=lambda message: True)
def menu(message):
    lang = users.get(message.chat.id, "kz")
    t = texts[lang]

    if message.text == t["ayat"]:
        bot.send_message(message.chat.id, random.choice(ayatlar))

    elif message.text == t["nashid"]:
        try:
            bot.send_audio(message.chat.id, open(random.choice(nashidter), 'rb'))
        except:
            bot.send_message(message.chat.id, "Файл жоқ")

    elif message.text == t["qiraat"]:
        try:
            bot.send_audio(message.chat.id, open(random.choice(qiraat), 'rb'))
        except:
            bot.send_message(message.chat.id, "Файл жоқ")

    elif message.text == t["movie"]:
        bot.send_message(message.chat.id, random.choice(movies))

    elif message.text == t["photo"]:
        bot.send_photo(message.chat.id, photo)

# 🤖 күнделікті аят
def daily():
    while True:
        for user_id in users:
            try:
                bot.send_message(user_id, "📖 " + random.choice(ayatlar))
            except:
                pass
        time.sleep(86400)

threading.Thread(target=daily).start()

bot.polling()
