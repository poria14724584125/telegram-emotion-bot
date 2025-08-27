import telebot
from dotenv import load_dotenv
import os

# بارگذاری توکن‌ها از فایل .env
load_dotenv()
TOKEN = os.getenv("TELEGRAM_TOKEN")

bot = telebot.TeleBot(TOKEN)

# دستور /start
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "سلام! من ربات یادآوری احساسات و خاطرات شما هستم 😊\nبرای ثبت احساس /feel و برای ثبت خاطره /memory رو بزن.")

# دستور پیش‌فرض
@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, "برای ثبت احساس /feel و برای ثبت خاطره /memory رو وارد کن.")

# اجرای ربات
bot.polling()
