# ⚡ دليل البدء السريع

## 🎯 ملخص سريع لنشر البوت

### المتطلبات (5 دقائق)

- [ ] حساب GitHub
- [ ] حساب Render (مجاني)
- [ ] بوت Telegram من @BotFather

---

## 📋 الخطوات بالترتيب

### 1️⃣ إنشاء بوت Telegram (دقيقة واحدة)

```
1. افتح Telegram → ابحث عن @BotFather
2. أرسل: /newbot
3. اختر اسم واسم مستخدم
4. احفظ التوكن
```

### 2️⃣ رفع على GitHub (3 دقائق)

```bash
# على GitHub.com
1. New repository → telegram-ai-bot
2. Public → Create

# في Terminal
cd /home/ubuntu/telegram-ai-bot
git remote add origin https://github.com/YOUR_USERNAME/telegram-ai-bot.git
git push -u origin main
```

### 3️⃣ نشر على Render (5 دقائق)

```
1. render.com → New Web Service
2. Connect GitHub → اختر telegram-ai-bot
3. إعدادات:
   - Runtime: Python 3
   - Build: pip install -r requirements.txt
   - Start: python bot.py
   - Plan: Free
4. Environment Variables:
   - TELEGRAM_BOT_TOKEN = [توكن البوت]
   - OPENAI_API_KEY = sk-test-key
5. Create Web Service
```

### 4️⃣ اختبار (دقيقة واحدة)

```
1. افتح البوت في Telegram
2. أرسل: /start
3. اسأل أي سؤال!
```

---

## 🔗 روابط مهمة

| الخدمة | الرابط |
|--------|--------|
| GitHub | https://github.com |
| Render | https://render.com |
| BotFather | https://t.me/botfather |
| OpenAI Platform | https://platform.openai.com |

---

## 📚 أدلة مفصلة

- **رفع على GitHub**: اقرأ `DEPLOY_GITHUB.md`
- **نشر على Render**: اقرأ `DEPLOY_RENDER.md`
- **استخدام البوت**: اقرأ `README.md`

---

## ⚠️ ملاحظات مهمة

1. **الخطة المجانية على Render**:
   - البوت ينام بعد 15 دقيقة من عدم النشاط
   - يستيقظ تلقائياً عند إرسال رسالة
   - قد يستغرق 30 ثانية للاستجابة بعد النوم

2. **OpenAI API**:
   - البوت مُعد لاستخدام API مجاني
   - للاستخدام المكثف، استخدم OpenAI الرسمي

3. **الأمان**:
   - لا تشارك توكن البوت مع أحد
   - لا ترفع ملف `.env` على GitHub

---

## 🎉 مبروك!

الآن لديك بوت ذكاء اصطناعي يعمل 24/7 مجاناً! 🚀
