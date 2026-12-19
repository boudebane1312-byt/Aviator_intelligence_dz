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
        "اختر الخدمة:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "analysis":
        text = "📊 أرسل معاملات الجولات السابقة مفصولة بفواصل، مثال:\n1.25, 2.40, 1.10, 5.60"
    elif query.data == "guide":
        text = "📈 النتائج عشوائية. لا توجد استراتيجية تضمن الربح."
    else:
        text = "🤖 Aviator Intelligence DZ\nتحليل إحصائي فقط."

    await query.edit_message_text(text)

async def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(buttons))

    await app.initialize()
    await app.start()
    await app.updater.start_polling()

    await asyncio.Event().wait()

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
