import traceback
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, CallbackQueryHandler, filters, ContextTypes
from config import TELEGRAM_TOKEN, GROQ_API_KEY
from utils.logger import logger
from handlers.start import start
from handlers.messages import handle_message
from handlers.callbacks import button_callback

async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    logger.error(f"حدث خطأ غير متوقع: {context.error}")
    traceback.print_exc()
    
    try:
        if update and update.effective_chat:
            await context.bot.send_message(
                chat_id=update.effective_chat.id,
                text="⚠️ حدث خطأ غير متوقع أثناء المعالجة. يرجى المحاولة لاحقاً."
            )
    except:
        pass

if __name__ == '__main__':
    if not TELEGRAM_TOKEN:
        print("❌ Error: TELEGRAM_TOKEN is missing in .env")
        exit(1)
    if not GROQ_API_KEY:
        print("❌ Error: GROQ_API_KEY is missing in .env")
        exit(1)
    
    # Check if we are running in a directory where we can import the modules
    import sys
    import os
    
    # -------------------------------------------------------------------------
    # 🛠️ Fix: Ensure strict file path isolation
    # -------------------------------------------------------------------------
    # Force the Current Working Directory (CWD) to be the directory containing this script.
    # This prevents files (logs, databases, etc.) from being created in C:\Users\Imad
    # or wherever the terminal session was started.
    project_root = os.path.dirname(os.path.abspath(__file__))
    os.chdir(project_root)
    print(f"📂 Working Directory set to: {os.getcwd()}")
    # -------------------------------------------------------------------------

    sys.path.append(project_root)

    print("==================================================")
    print("   🤖  N A H W   P R O   B O T   S Y S T E M  🤖")
    print("==================================================")
    print("")

    logger.info("🚀 System is initializing...")

    application = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
    
    application.add_handler(CommandHandler('start', start))
    application.add_handler(CallbackQueryHandler(button_callback))
    application.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message))
    application.add_error_handler(error_handler)
    
    logger.info("✅ Bot is online and ready to serve!")
    print("")
    print("==================================================")
    print("      ✅  B O T   I S   R U N N I N G  ✅")
    print("==================================================")
    
    application.run_polling()
