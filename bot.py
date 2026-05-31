from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
import os

TOKEN = os.environ["8549801262:AAFukZkiwA7lV0_ibzML4xOYH07gFnJudyg"]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🙏 Welcome to Avadh Glo Computer Institute Munderwa\n\n📞 6391231388\n📞 7007031819"
    )

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))

print("Bot Running...")
app.run_polling()
