import urllib.parse
from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from config import BOT_USERNAME, DEV_LINK

def get_main_keyboard() -> InlineKeyboardMarkup:
    # 1. تعريف رابط المشاركة هنا لكي يعمل الزر
    share_text = "جرب هذا البوت الرائع لتصحيح وإعراب النصوص العربية بالذكاء الاصطناعي! 🚀"
    share_url = f"https://t.me/share/url?url=https://t.me/{BOT_USERNAME}&text={urllib.parse.quote(share_text)}"

    keyboard = [
        [
            InlineKeyboardButton("📝 تصحيح إملائي", callback_data='fix_spelling'),
            InlineKeyboardButton("🔍 إعراب مفصل", callback_data='grammar_analysis'),
            InlineKeyboardButton("📚 شرح كلمة", callback_data='word_explain'),
        ],
        [
            InlineKeyboardButton("🎨 تنسيق وتحسين", callback_data='format_text'),
            InlineKeyboardButton("📑 تلخيص ذكي", callback_data='summarize'),
            InlineKeyboardButton("🔡 تشكيل للنص", callback_data='add_tashkeel'),
        ],
        [
            InlineKeyboardButton("🔑 كلمات مفتاحية", callback_data='keywords'),
            InlineKeyboardButton("🏷️ هاشتاغات", callback_data='hashtags'),
            InlineKeyboardButton("🔄 خدمة الترجمة", callback_data='translate'),
        ],
        # السطر الرابع: زر الإنهاء (الأهم)
        [
            InlineKeyboardButton("❌ إنهاء / نص جديد", callback_data='clear_session')
        ],
        # السطر الخامس: المشاركة والمطور
        [
            InlineKeyboardButton("📤 مشاركة البوت", url=share_url),
            InlineKeyboardButton("👨‍💻 راسل المطور", url=DEV_LINK),
        ]
    ]
    return InlineKeyboardMarkup(keyboard)

def get_footer_keyboard() -> InlineKeyboardMarkup:
    share_text = "جرب هذا البوت الرائع لتصحيح وإعراب النصوص العربية بالذكاء الاصطناعي! 🚀"
    share_url = f"https://t.me/share/url?url=https://t.me/{BOT_USERNAME}&text={urllib.parse.quote(share_text)}"
    
    keyboard = [
        [
            InlineKeyboardButton("❌ إنهاء / نص جديد", callback_data='clear_session'),
        ],
        [
             InlineKeyboardButton("👨‍💻 راسل المطور", url=DEV_LINK),
             InlineKeyboardButton("📤 مشاركة البوت", url=share_url),
        ]
    ]
    return InlineKeyboardMarkup(keyboard)

def get_welcome_keyboard() -> InlineKeyboardMarkup:
    keyboard = [
        [InlineKeyboardButton("👨‍💻 تواصل مع المطور", url=DEV_LINK)]
    ]
    return InlineKeyboardMarkup(keyboard)

def get_subscription_markup(missing_channels: list) -> InlineKeyboardMarkup:
    keyboard = []
    for channel in missing_channels:
        clean_name = channel.replace("@", "")
        keyboard.append([InlineKeyboardButton(f"اشترك في {channel} 📢", url=f"https://t.me/{clean_name}")])
    
    keyboard.append([InlineKeyboardButton("✅ تم الاشتراك (تحقق)", callback_data="verify_sub")])
    return InlineKeyboardMarkup(keyboard)
