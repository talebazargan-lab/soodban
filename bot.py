from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "سلام! 🌟\n"
        "به ربات SoodBan خوش آمدی.\n\n"
        "من دستیار شناسایی فرصت‌های آربیتراژ هستم.\n"
        "به‌زودی قیمت صرافی‌های ایرانی را بررسی می‌کنم."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "دستورات ربات:\n"
        "/start - شروع ربات\n"
        "/scan - بررسی فرصت‌ها\n"
        "/prices - مشاهده قیمت‌ها\n"
        "/status - وضعیت ربات"
    )

print("SoodBan code is ready!")
