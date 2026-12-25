from telegram import Update
import os
import requests
from telegram.ext import Application, CommandHandler, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "سلام! 🌟\n"
        "به SoodBan خوش آمدی!\n\n"
        "ربات با موفقیت راه‌اندازی شد.\n"
        "به‌زودی فرصت‌های آربیتراژ را بررسی می‌کنیم."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "دستورات SoodBan:\n"
        "/start - شروع\n"
        "/help - راهنما\n"
        "/scan - بررسی فرصت‌ها\n"
        "/prices - مشاهده قیمت‌ها\n"
        "/status - وضعیت ربات"
    )
async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "وضعیت SoodBan: 🟢 فعال\n\n"
        "اتصال ربات: برقرار\n"
        "بررسی قیمت‌ها: هنوز راه‌اندازی نشده\n"
        "معاملات خودکار: غیرفعال"
    )
async def prices(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📊 قیمت‌های SoodBan\n\n"
        "اتصال به صرافی‌ها: هنوز راه‌اندازی نشده\n"
        "دریافت قیمت لحظه‌ای: در حال توسعه\n\n"
        "به‌زودی قیمت‌ها و فرصت‌های آربیتراژ نمایش داده می‌شوند."
    )
def main():
    token = os.environ["BOT_TOKEN"]

    app = Application.builder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("status", status))
    app.add_handler(CommandHandler("prices", prices))
    print("SoodBan is running!")

    app.run_polling()

if __name__ == "__main__":
    main()
