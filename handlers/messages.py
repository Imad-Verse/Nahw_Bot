from telegram import Update
from telegram.ext import ContextTypes
from ui.keyboards import get_main_keyboard, get_subscription_markup
from middlewares.subscription import check_subscription

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.effective_user:
        return
        
    user_id = update.effective_user.id
    text = update.message.text
    
    if text is None or (isinstance(text, str) and len(text.strip()) == 0):
        await update.message.reply_text("⚠️ يرجى إرسال نص للتحليل.")
        return
    
    missing = await check_subscription(user_id, context.bot)
    if missing:
        await update.message.reply_text(
            "⚠️ عذراً، يجب عليك الاشتراك في قنوات البوت أولاً:",
            reply_markup=get_subscription_markup(missing)
        )
        return

    context.user_data['current_text'] = text
    
    response_text = """
✅ استلمت النص بنجاح!

الآن، اختر الخدمة التي تريد تطبيقها من القائمة أدناه: 👇
"""
    
    await update.message.reply_text(
        response_text,
        reply_markup=get_main_keyboard()
    )
