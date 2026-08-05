import os
import random
import datetime
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters

# توكن البوت
TOKEN = os.environ.get("TOKEN", "حط_التوكن_حقك_هنا")

# 1. أمر البدء
def start(update, context):
    user = update.effective_user.first_name
    update.message.reply_text(f"أهلاً بك يا {user}! 🚀 أنا بوتك الأسطوري الشامل. اكتب /menu لعرض جميع الخدمات والأوامر الخارقة.")

# 2. القائمة الشاملة
def menu_command(update, context):
    menu_text = (
        "🔥 **القائمة الشاملة للخدمات والأوامر الخارقة:**\n\n"
        "🛠 **أوامر الإدارة والأدوات:**\n"
        "• /start - بدء التشغيل والترحيب\n"
        "• /menu - عرض هذه القائمة الشاملة\n"
        "• /info - معلومات النظام والسيرفر\n"
        "• /ping - فحص سرعة استجابة البوت\n"
        "• /id - معرفة الآيدي (ID) الخاص بك\n"
        "• /time - عرض التاريخ والوقت الحالي\n\n"
        "🎮 **أوامر الترفيه والألعاب:**\n"
        "• /joke - نكتة عشوائية تضحكك\n"
        "• /roll - رمي نرد عشوائي (من 1 إلى 6)\n"
        "• /coin - رمي عملة (صورة أو كتابة)\n"
        "• /quote - حكمة أو مقولة عميقة عشوائية\n\n"
        "🔢 **أوامر الحساب والأدوات الذكية:**\n"
        "• /calc [رقمين] - جمع رقمين (مثال: /calc 10 20)\n"
        "• /repeat [كلمة] - تكرار الكلام بأسلوب مضحك\n\n"
        "اختر الأمر المناسب وتمتع بالخدمة! ⚡"
    )
    update.message.reply_text(menu_text, parse_mode="Markdown")

# 3. معلومات النظام
def info_command(update, context):
    update.message.reply_text("💻 البوت يعمل بأعلى كفاءة، ومبرمج بلغة بايثون، ومستضاف على سيرفرات سحابية قوية جداً!")

# 4. فحص السرعة
def ping_command(update, context):
    update.message.reply_text("Pong! 🏓 السرعة ممتازة والبوت شغال 100%.")

# 5. جلب الآيدي
def id_command(update, context):
    user = update.effective_user
    update.message.reply_text(f"👤 اسمك: {user.first_name}\n🆔 الآيدي الخاص بك: `{user.id}`", parse_mode="Markdown")

# 6. الوقت والتاريخ
def time_command(update, context):
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    update.message.reply_text(f"🕒 الوقت والتاريخ الحالي على السيرفر:\n`{now}`", parse_mode="Markdown")

# 7. نكت مضحكة
def joke_command(update, context):
    jokes = [
        "مر واحد خطفوه، قالوا له لا تتحرك.. قال: طيب.",
        "فيه محشش سألوه: وش أبطل شهادة بالعالم؟ قال: شهادة الميلاد لأن الواحد يأخذها وهو نايم!",
        "واحد يقول لمحشش: اخوك مات.. قال: إي والله الصبر زين كان فيه حيل يقوم.",
        "مرة واحد بلع ريقه.. لقى طعمه فواكه!"
    ]
    update.message.reply_text(random.choice(jokes))

# 8. رمي النرد
def roll_command(update, context):
    result = random.randint(1, 6)
    update.message.reply_text(f"🎲 طلع لك رقم: {result}")

# 9. رمي العملة (صورة أو كتابة)
def coin_command(update, context):
    result = random.choice(["صورة (Heads) 🪙", "كتابة (Tails) 🪙"])
    update.message.reply_text(f"رميت العملة وطلعت: {result}")

# 10. حكم ومقولات
def quote_command(update, context):
    quotes = [
        "\"النجاح ليس عدم ارتكاب الأخطاء، النجاح هو عدم تكرارها.\"",
        "\"العقل الحاني أفضل من ألف نصيحة.\"",
        "\"اصنع لنفسك يومًا جميلاً ولا تنتظر أن يصنعه لك الآخرون.\""
    ]
    update.message.reply_text(random.choice(quotes))

# 11. آلة حاسبة بسيطة للجمع
def calc_command(update, context):
    try:
        args = context.args
        if len(args) < 2:
            update.message.reply_text("⚠️ يرجى إدخال رقمين بعد الأمر.\nمثال: `/calc 15 25`", parse_mode="Markdown")
            return
        num1 = float(args[0])
        num2 = float(args[1])
        result = num1 + num2
        update.message.reply_text(f"🔢 الناتج يساوي: `{result}`", parse_mode="Markdown")
    except ValueError:
        update.message.reply_text("❌ خطأ: تأكد من إدخال أرقام صحيحة وليست حروف.")

# 12. تكرار الكلام
def repeat_command(update, context):
    text = " ".join(context.args)
    if not text:
        update.message.reply_text("اكتب كلام بعد الأمر عشان أكرره لك. مثال: `/repeat هلا والله`", parse_mode="Markdown")
        return
    update.message.reply_text(f"قريت وعرفت تقول: {text} 🤖🦜")

# 13. الرد التلقائي الذكي على أي كلام عادي
def handle_message(update, context):
    text = update.message.text
    update.message.reply_text(f"وصلتني رسالتك: «{text}». اكتب /menu عشان تشوف كل الأشياء اللي أقدر أسويها لك! 💡")

def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher
    
    # ربط جميع الأوامر الخارقة بالبوت
    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CommandHandler("menu", menu_command))
    dp.add_handler(CommandHandler("info", info_command))
    dp.add_handler(CommandHandler("ping", ping_command))
    dp.add_handler(CommandHandler("id", id_command))
    dp.add_handler(CommandHandler("time", time_command))
    dp.add_handler(CommandHandler("joke", joke_command))
    dp.add_handler(CommandHandler("roll", roll_command))
    dp.add_handler(CommandHandler("coin", coin_command))
    dp.add_handler(CommandHandler("quote", quote_command))
    dp.add_handler(CommandHandler("calc", calc_command))
    dp.add_handler(CommandHandler("repeat", repeat_command))
    
    # الرد على الدردشة العادية
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, handle_message))
    
    # تشغيل البوت
    updater.start_polling()
    updater.idle()

if __name__ == '__main__':
    main()
