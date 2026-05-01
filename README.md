# 🤖 Nahw Pro Bot | بوت النحو الاحترافي

بوت تيليجرام متطور يعتمد على الذكاء الاصطناعي (Groq AI) لمساعدة المستخدمين في قواعد اللغة العربية والنحو والصرف.

## ✨ المميزات
- **إعراب الجمل**: تحليل نحوي دقيق للجمل العربية.
- **شرح القواعد**: تبسيط القواعد النحوية والصرفية.
- **ذكاء اصطناعي فائق**: مدعوم بنماذج Llama 3 عبر Groq للسرعة والدقة.
- **واجهة سهلة**: أزرار تفاعلية وتجربة مستخدم سلسة.
- **نظام الاشتراك الإجباري**: التأكد من انضمام المستخدم لقنواتك قبل البدء.

## 🚀 كيفية التشغيل

### 1. المتطلبات
- Python 3.10 أو أحدث.
- توكن بوت من [@BotFather](https://t.me/BotFather).
- مفتاح API من [Groq Console](https://console.groq.com/).

### 2. التثبيت
قم بتحميل المشروع وتثبيت المكتبات المطلوبة:
```bash
git clone https://github.com/your-username/NahwBot.git
cd NahwBot
pip install -r requirements.txt
```

### 3. الإعداد
قم بتغيير اسم الملف `.env.example` إلى `.env` وقم بإضافة مفاتيحك الخاصة:
```env
TELEGRAM_TOKEN=your_token_here
GROQ_API_KEY=your_api_key_here
```

### 4. التشغيل
```bash
python main.py
```

## 🛠️ التقنيات المستخدمة
- [python-telegram-bot](https://github.com/python-telegram-bot/python-telegram-bot) - للتفاعل مع واجهة برمجة تطبيقات تيليجرام.
- [Groq SDK](https://github.com/groq/groq-python) - لدمج الذكاء الاصطناعي.
- [python-dotenv](https://github.com/theskumar/python-dotenv) - لإدارة متغيرات البيئة.

## 👤 المطور
- **Imad** - [@abulharith_imad](https://t.me/abulharith_imad)

---
تم تطوير هذا البوت لخدمة لغة الضاد. 🤲
