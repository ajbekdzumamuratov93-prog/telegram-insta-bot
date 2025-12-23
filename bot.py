from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
import instaloader
import os

TOKEN = "8481038053:AAFCFyLfEjI7Leagf1AkIqiPPVqV2V5Gu8Y"

USERS_FILE = "users.txt"

def save_user(user_id):
    if not os.path.exists(USERS_FILE):
        open(USERS_FILE, "w").close()

    with open(USERS_FILE, "r") as f:
        users = f.read().splitlines()

    if str(user_id) not in users:
        with open(USERS_FILE, "a") as f:
            f.write(str(user_id) + "\n")

    return len(users) + 1

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    count = save_user(update.effective_user.id)
    await update.message.reply_text(
        "Assalomu alaykum 👋\n"
        "Mening ismim Samandar\n"
        "Instagram link tashlang 🎥\n\n"
        f"👥 Foydalanuvchilar: {count}"
    )

async def download_instagram(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if "instagram.com" not in text:
        return

    await update.message.reply_text("⏳ Video yuklanmoqda...")

    loader = instaloader.Instaloader(
        download_videos=True,
        download_comments=False,
        save_metadata=False,
        post_metadata_txt_pattern=""
    )

    shortcode = text.split("/")[-2]
    post = instaloader.Post.from_shortcode(loader.context, shortcode)
    loader.download_post(post, target="downloads")

    for file in os.listdir("downloads"):
        if file.endswith(".mp4"):
            await update.message.reply_video(video=open(f"downloads/{file}", "rb"))
            os.remove(f"downloads/{file}")

async def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, download_instagram))

    print("Bot ishlayapti...")
    app.run_polling()

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
