import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📊 تحليل النتائج", callback_data="analysis")],
        [InlineKeyboardButton("📈 طريقة اللعب", callback_data="guide")],
        [InlineKeyboardButton("ℹ️ حول البوت", callback_data="about")]
    ]

    await update.message.reply_text(
        "🚀 مرحباً بك في Aviator Intelligence DZ\n\n"
        "نظام التحليل الإحصائي للعبة Aviator.\n"
        "اختر الخدمة التي تريدها:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "analysis":
        text = (
            "📊 التحليل الإحصائي\n\n"
            "أدخل معاملات الجولات السابقة بهذا الشكل:\n"
            "1.25, 2.40, 1.10, 5.60\n\n"
            "سنحسب المتوسط والتوزيع الإحصائي.\n"
            "لا يمكن ضمان نتيجة الجولة القادمة."
        )
    elif query.data == "guide":
        text = "📈 لا تراهن بأموال لا تستطيع تحمل خسارتها."
    else:
        text = "🤖 Aviator Intelligence DZ\nبوت للتحليل الإحصائي وليس لضمان التوقعات."

    await query.edit_message_text(text)

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(buttons))
    app.run_polling()

if __name__ == "__main__":
    main()
