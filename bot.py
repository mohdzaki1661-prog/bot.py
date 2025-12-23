import os
import yt_dlp
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, CallbackQuery_Context, ContextTypes, CallbackQueryHandler

# --- CONFIGURATION ---
BOT_TOKEN =8552348984:AAHojqzX1Qn3Rqe5PwuJEZdRU1Gz8-utRFI 
INSTAGRAM_URL = "https://www.instagram.com/realaryan_88?igsh=MXM0ZWgzOGRyMWM5eQ=="
YOUTUBE_URL = "https://youtube.com/@aryanbhaivlogs-d7l?si=Lq7U0NzQHpOA59pA"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📸 Follow Instagram", url=INSTAGRAM_URL)],
        [InlineKeyboardButton("📺 Subscribe YouTube", url=YOUTUBE_URL)],
        [InlineKeyboardButton("✅ I have Followed & Subscribed", callback_data='verified')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "⚠️ **Verification Required!**\n\nPlease follow our social media to unlock the downloader.",
        reply_markup=reply_markup
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text
    if "youtube.com" in url or "youtu.be" in url or "instagram.com" in url:
        # User ko quality options dikhana (Verification ke baad)
        keyboard = [
            [InlineKeyboardButton("🎥 360p", callback_data=f"dl_360_{url}")],
            [InlineKeyboardButton("🎥 720p", callback_data=f"dl_720_{url}")],
            [InlineKeyboardButton("🎵 MP3 Audio", callback_data=f"dl_mp3_{url}")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await update.message.reply_text("Select Quality:", reply_markup=reply_markup)
    else:
        await update.message.reply_text("Please send a valid YT or Insta link.")

# Note: Isme downloading logic yt-dlp se connect hoga.
def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("Bot is running...")
    app.run_polling()

if __name__ == '__main__':
    main()
