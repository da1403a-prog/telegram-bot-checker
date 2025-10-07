import logging
import time
import traceback
import telebot
import gspread
from oauth2client.service_account import ServiceAccountCredentials

# --------------------------
# Настройки
# --------------------------
BOT_TOKEN = "7501352324:AAG2SrEONaB_iGOtRGAClYCMjuJPJO3IyiQ"
SHEET_NAME = "Название_вашего_спредшита"
SCOPE = ['https://spreadsheets.google.com/feeds', 'https://www.googleapis.com/auth/drive']

# --------------------------
# Настройка логирования
# --------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.StreamHandler()]
)

bot = telebot.TeleBot(BOT_TOKEN)

# --------------------------
# Подключение к Google Sheets
# --------------------------
try:
    creds = ServiceAccountCredentials.from_json_keyfile_name("creds.json", SCOPE)
    client = gspread.authorize(creds)
    sheet = client.open(SHEET_NAME).sheet1
    logging.info("Google Sheets успешно подключен")
except Exception as e:
    logging.exception("Ошибка подключения к Google Sheets")
    sheet = None

# --------------------------
# Функция генерации отчета
# --------------------------
def generate_report():
    try:
        # Здесь пример данных — в реальной версии считывать их из Google Sheets
        report = {
            'calories_sutki': 3150,
            'protein_meals': [45, 50, 40, 55],
            'protein_sutki': 190,
            'ofya_meals': [210, 220, 200, 180],
            'ofya_sutki': 1010
        }

        report_text = "✅ Отчёт выложен до 11 мск\n" \
                      "✅ Вся еда внесена в граммах/мл\n" \
                      f"{'✅ 3100-3200 ккал' if 3100 <= report['calories_sutki'] <= 3200 else '❌ 3100-3200 ккал (чем ближе к верху, тем лучше)'}\n" \
                      f"{'✅ 180+ г белков за раз' if all(p >= 180 for p in report['protein_meals']) else '❌ 180+ г белков за раз (недобор)'}\n" \
                      f"{'✅ 30+ г белков в сутки' if report['protein_sutki'] >= 30 else '❌ 30+ г белков в сутки (недобор)'}\n" \
                      f"{'✅ 200+ г ОФЯ за раз' if all(o >= 200 for o in report['ofya_meals']) else '❌ 200+ г ОФЯ за раз (недобор)'}\n" \
                      f"{'✅ 1000+ г ОФЯ за сутки' if report['ofya_sutki'] >= 1000 else '❌ 1000+ г ОФЯ за сутки (недобор)'}\n\n" \
                      "Расшифровка:\n\n" \
                      f"Калории:\nСутки: {report['calories_sutki']}\n\n" \
                      "Белки:\n" \
                      f"Прием пищи 1: {report['protein_meals'][0]}\n" \
                      f"Прием пищи 2: {report['protein_meals'][1]}\n" \
                      f"Прием пищи 3: {report['protein_meals'][2]}\n" \
                      f"Прием пищи 4: {report['protein_meals'][3]}\n" \
                      f"Сутки: {report['protein_sutki']}\n\n" \
                      "Овощи, фрукты, ягоды:\n" \
                      f"Прием пищи 1: {report['ofya_meals'][0]}\n" \
                      f"Прием пищи 2: {report['ofya_meals'][1]}\n" \
                      f"Прием пищи 3: {report['ofya_meals'][2]}\n" \
                      f"Прием пищи 4: {report['ofya_meals'][3]}\n" \
                      f"Сутки: {report['ofya_sutki']}"

        return report_text
    except Exception as e:
        logging.exception("Ошибка при формировании отчета")
        return "❌ Ошибка формирования отчета"

# --------------------------
# Обработчик команд Telegram
# --------------------------
@bot.message_handler(commands=['report'])
def send_report(message):
    logging.info(f"Получена команда /report от {message.from_user.username}")
    try:
        text = generate_report()
        bot.send_message(message.chat.id, text)
    except Exception as e:
        logging.exception("Ошибка при отправке отчета в Telegram")
        bot.send_message(message.chat.id, "❌ Не удалось отправить отчет")

# --------------------------
# Основной цикл
# --------------------------
if __name__ == "__main__":
    while True:
        try:
            logging.info("Бот запущен")
            bot.polling(none_stop=True)
        except Exception as e:
            logging.exception("Бот упал, перезапуск через 10 секунд")
            time.sleep(10)
