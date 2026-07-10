import os
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
    filters,
    MessageHandler,
)
BOT_TOKEN=os.getenv("BOT_TOKEN")
async def start(update:Update,context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("درود*______*ربات انلاین است")
async def help_command(update:Update,context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("دستور ها:\n/start - شروع\n/help - راهنما")
async def echo(update:Update,context:ContextTypes.DEFAULT_TYPE):
    text=update.message.text
    await update.message.reply_text(msg.text)
def main():
    app=ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start",start))
    app.add_handler(CommandHandler("help",help_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))
    app.run_polling()
if __name__=="__main__":
    main()