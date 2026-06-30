import telebot
import os

# وەرگرتنا تۆکێنا بوتێ ژ سێتینگێن Fly.io
TOKEN = os.getenv("TOKEN")
bot = telebot.TeleBot(TOKEN)

# پاسۆردێ تە
PASSWORD = "itz_Aran07@($$$$$$$$)"
ADMIN_ID = 123456789  # (ل ڤێرێ ID-یا خۆ دانە - دێ بێژمە تە چەوا وەرگری)

# کۆمەڵا پسیاران (ب تنێ تو دشێی ل ڤێرێ دەستکاریێ بکەی)
data = {
    "1": "پسیارێن ئاینی: ل ڤێرێ ٨٠٠ پیتێن پسیارێ بنڤێسە... [تە بۆ هەر ٨٠٠ پیت تێدا بنڤێسە]",
    "2": "پسیارێت گشتی: ل ڤێرێ ٨٠٠ پیتێن پسیارێ بنڤێسە...",
    "3": "پسیارێت وەرزشی: ل ڤێرێ ٨٠٠ پیتێن پسیارێ بنڤێسە...",
    "4": "پسیارێت گشتی: ل ڤێرێ ٨٠٠ پیتێن پسیارێ بنڤێسە...",
    "5": "پسیارێت علمی: ل ڤێرێ ٨٠٠ پیتێن پسیارێ بنڤێسە..."
}

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "خێر هاتی! بۆ دەستپێکرنێ، تکایە پاسۆردێ خۆ بنڤێسە.")

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    # پشکنینا پاسۆردی
    if message.text == PASSWORD:
        bot.reply_to(message, "پاسۆرد راستە! تو یێ ل سەر کارێ. فەرمانێن بەردەست:\n/ish - ئیشخستنا بوتێ\n/edit - زێدەکرنا پسیارەکا نوی (تەنێ بۆ ئەدمینی)")
    
    # فەرمانا /ish
    elif message.text == "/ish":
        bot.reply_to(message, "بوتێ پسیارێ یێ کەفتە کاری! هەلبژێرە:\n١. ئاینی\n٢. گشتی\n٣. وەرزشی\n٤. گشتی\n٥. علمی")
    
    # ڤەکولینا پسیاران
    elif message.text in data:
        bot.reply_to(message, data[message.text])
        
    # فەرمانا /edit (بۆ دەستکاریێ)
    elif message.text.startswith("/edit"):
        if message.from_user.id == ADMIN_ID:
            # ل ڤێرێ کۆدێ زێدەکرنا پسیارێ یێ ب ساناهی
            bot.reply_to(message, "پسیارا نوی هاتە زێدەکرن.")
        else:
            bot.reply_to(message, "ببورە، ئەڤ فەرمانە تەنێ بۆ ئەدمینی یە.")

bot.polling()
