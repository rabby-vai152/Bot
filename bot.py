from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
from flask import Flask, requests
import os

# BotFather থেকে পাওয়া টোকেন
TOKEN = os.getenv("BOT_TOKEN", "8275963082:AAE7pzNL_lsWuVWmsIks3_L_HGyqn3HMWOM")
# Railway বা Replit-এ হোস্ট করা URL (https:// দিয়ে শুরু হবে)
WEBHOOK_URL = os.getenv("WEBHOOK_URL", "https://your-domain.up.railway.app")

# Flask অ্যাপ তৈরি
app = Flask(__name__)

# বাটন মেনু
keyboard = [
    ["📜 Help", "ℹ️ Info"],
    ["❌ Exit"]
]

# /start কমান্ড
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    await update.message.reply_text(
        "হাই! আমি তোমার Telegram Bot 🤖\nমেনু থেকে একটি বেছে নাও:",
        reply_markup=reply_markup
    )

# /help কমান্ড
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("কমান্ড:\n/start - শুরু\n/help - সাহায্য")

# বাটন ও অটো রিপ্লাই
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if text == "📜 Help":
        await update.message.reply_text("এটা হেল্প সেকশন।")
    elif text == "ℹ️ Info":
        await update.message.reply_text("এটা ইনফো সেকশন।")
    elif text == "❌ Exit":
        await update.message.reply_text("বিদায়! 👋")
    else:
        await update.message.reply_text(f"তুমি লিখেছো: {text}")

# Telegram বট অ্যাপ তৈরি
tg_app = ApplicationBuilder().token(TOKEN).build()
tg_app.add_handler(CommandHandler("start", start))
tg_app.add_handler(CommandHandler("help", help_command))
tg_app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

# Flask রুট
@app.route("/")
def index():
    return "Bot চলছে 🚀"

@app.route(f"/{TOKEN}", methods=["POST"])
def webhook():
    update = Update.de_json(request.get_json(force=True), tg_app.bot)
    tg_app.update_queue.put(update)
    return "OK"

if __name__ == "__main__":
    import asyncio
    from telegram import Bot

    # Webhook সেট করা
    bot = Bot(TOKEN)
    asyncio.run(bot.set_webhook(f"{WEBHOOK_URL}/{TOKEN}"))

    # Flask চালানো
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
