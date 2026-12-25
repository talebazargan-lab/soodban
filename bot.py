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
    try:
        response = requests.get(
            "https://apiv2.nobitex.ir/v3/orderbook/BTCIRT",
            timeout=10
        )
        response.raise_for_status()
        data = response.json()

        bids = data["bids"]
        asks = data["asks"]

        if not bids or not asks:
            raise ValueError("Order book is empty")

        buy_price = float(asks[0][0])
        sell_price = float(bids[0][0])

        message = (
            "📊 قیمت لحظه‌ای بیت‌کوین در نوبیتکس\n\n"
            f"🟢 بهترین قیمت خرید: {buy_price:,.0f} ریال\n"
            f"🔴 بهترین قیمت فروش: {sell_price:,.0f} ریال\n"
        )

    except Exception as e:
        print(f"Nobitex error: {e}")
        message = "❌ دریافت قیمت از نوبیتکس ناموفق بود."
    await update.message.reply_text(message)


async def wallex_prices(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        response = requests.get(
            "https://api.wallex.ir/v1/depth?symbol=BTCTMN",
            timeout=10
        )
        response.raise_for_status()
        data = response.json()

        result = data["result"]
        asks = result["ask"]
        bids = result["bid"]

        buy_price = float(asks[0]["price"])
        sell_price = float(bids[0]["price"])

        message = (
            "📊 قیمت بیت‌کوین در والکس\n\n"
            f"🟢 قیمت خرید ما: {buy_price:,.0f} تومان\n"
            f"🔴 قیمت فروش ما: {sell_price:,.0f} تومان"
        )

    except Exception as e:
        print(f"Wallex error: {e}")
        message = "❌ دریافت قیمت از والکس ناموفق بود."

    await update.message.reply_text(message)
def main():
    token = os.environ["BOT_TOKEN"]

    app = Application.builder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("status", status))
    app.add_handler(CommandHandler("prices", prices))
    app.add_handler(CommandHandler("wallex", wallex_prices))
    print("SoodBan is running!")

    app.run_polling()

if __name__ == "__main__":
    main()
