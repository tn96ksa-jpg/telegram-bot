import os
import telegram
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters

# استبدل هذا التوكن بتوكن بوتك الحقيقي
TOKEN = os.environ.get("TOKEN", "حط_التوكن_حقك_هنا")

def start(update, context):
    context.bot.send_message(chat_id=update.effective_chat.id, text="أهلاً بك! البوت يعمل بنجاح 🚀")

def echo(update, context):
    text = update.message.text
    update.message.reply_text(f"أرسلت لي: {text}")

def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher
    
    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, echo))
    
    updater.start_polling()
    updater.idle()

if __name__ == '__main__':
    main()
