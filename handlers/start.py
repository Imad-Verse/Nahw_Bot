from telegram import Update
from telegram.ext import ContextTypes
from ui.keyboards import get_subscription_markup, get_welcome_keyboard
from middlewares.subscription import check_subscription

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    
    missing = await check_subscription(user_id, context.bot)
    if missing:
        await context.bot.send_message(
            chat_id=update.effective_chat.id,
            text="⚠️ عذراً، يجب عليك الاشتراك في قنوات البوت أولاً لاستخدامه:",
            reply_markup=get_subscription_markup(missing)
        )
        return

    user_name = update.effective_user.first_name
    welcome_text = f"""
👋 أهلاً بك يا {user_name} في (نحو برو | Nahw Pro)

أنا مساعدك اللغوي الذكي المعتمد على أحدث تقنيات الذكاء الاصطناعي. 🤖

🎯 ماذا يمكنني أن أفعل لك؟
• تصحيح الأخطاء الإملائية والنحوية.
• إعراب الجمل المعقدة إعراباً مفصلاً.
• تشكيل النصوص وتنسيقها باحترافية.
• التلخيص والترجمة الدقيقة.

🚀 للبدء: فقط أرسل لي النص الذي تريد معالجته.
"""
    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text=welcome_text,
        reply_markup=get_welcome_keyboard()
    )
