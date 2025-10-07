import telebot
import gspread
from oauth2client.service_account import ServiceAccountCredentials

# === 🔹 Настройки ===
BOT_TOKEN = "ВСТАВЬ_СЮДА_СВОЙ_ТОКЕН_ОТ_BOTFATHER"
SHEET_NAME = "Нормы участников"

# === 🔹 Подключение к Google Sheets ===
scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
creds = ServiceAccountCredentials.from_json_keyfile_name("creds.json", scope)
client = gspread.authorize(creds)
sheet = client.open(SHEET_NAME).sheet1

# === 🔹 Инициализация бота ===
bot = telebot.TeleBot(BOT_TOKEN)

# === 🔹 Функция для получения норм участника ===
def get_user_norms(user_id):
    data = sheet.get_all_records()
    for row in data:
        if str(row["id"]) == str(user_id):
            return row
    return None

# === 🔹 Обработчик команд ===
@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(message, "Привет! 👋 Пришли свой отчёт (текст, скриншот или файл). Я сверю его с твоими нормами.")

# === 🔹 Обработка текстовых сообщений ===
@bot.message_handler(content_types=["text"])
def handle_text(message):
    user_id = message.from_user.id
    norms = get_user_norms(user_id)
    if not norms:
        bot.reply_to(message, "Тебя нет в таблице норм 😕 Обратись к куратору.")
        return

    text = message.text.lower()

    # Пример простой проверки — бот ищет цифры калорий
    import re
    calories = re.findall(r"\d+", text)
    if calories:
        calories = int(calories[0])
        low = norms["калории"] - 100
        high = norms["калории"]
        if low <= calories <= high:
            bot.reply_to(message, f"✅ Отлично! Калории ({calories}) в норме ({low}-{high})")
        else:
            bot.reply_to(message, f"⚠️ Калории ({calories}) вне диапазона нормы ({low}-{high})")
    else:
        bot.reply_to(message, "Не нашёл калории в сообщении. Пришли данные в формате: 'калории 2150'")

# === 🔹 Обработка файлов и фото ===
@bot.message_handler(content_types=["photo", "document"])
def handle_files(message):
    bot.reply_to(message, "📎 Отчёт получен! (Пока анализ фото не подключён, но можно добавить ИИ позже.)")

# === 🔹 Запуск бота ===
print("✅ Бот запущен и работает...")
bot.polling(none_stop=True)