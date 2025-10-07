import telebot

TOKEN = "7501352324:AAG2SrEONaB_iGOtRGAClYCMjuJPJO3IyiQ"

bot = telebot.TeleBot(TOKEN)

try:
    me = bot.get_me()
    print("✅ Бот подключен!")
    print("Информация о боте:")
    print(f"ID: {me.id}")
    print(f"Имя: {me.first_name}")
    print(f"Юзернейм: @{me.username}")
except Exception as e:
    print("❌ Ошибка подключения:")
    print(e)