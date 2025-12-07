# 📤 دليل رفع المشروع على GitHub

## الخطوات:

### 1. إنشاء Repository على GitHub

1. اذهب إلى [GitHub](https://github.com)
2. سجل الدخول إلى حسابك
3. اضغط على زر **"+"** في الأعلى → اختر **"New repository"**
4. املأ البيانات:
   - **Repository name**: `telegram-ai-bot`
   - **Description**: `بوت تيليجرام ذكي مدعوم بالذكاء الاصطناعي`
   - **Public** أو **Private**: اختر حسب رغبتك
   - **لا تضف** README أو .gitignore أو license (المشروع جاهز)
5. اضغط **"Create repository"**

### 2. رفع الكود

بعد إنشاء الـ repository، ستظهر لك صفحة بها أوامر. استخدم هذه الأوامر:

```bash
cd /home/ubuntu/telegram-ai-bot
git remote add origin https://github.com/YOUR_USERNAME/telegram-ai-bot.git
git branch -M main
git push -u origin main
```

**ملاحظة:** استبدل `YOUR_USERNAME` باسم المستخدم الخاص بك على GitHub.

### 3. إدخال بيانات الدخول

عند تنفيذ أمر `git push`، سيطلب منك:
- **Username**: اسم المستخدم على GitHub
- **Password**: استخدم **Personal Access Token** (ليس كلمة المرور العادية)

### 4. إنشاء Personal Access Token

إذا لم يكن لديك Token:

1. اذهب إلى: https://github.com/settings/tokens
2. اضغط **"Generate new token"** → **"Generate new token (classic)"**
3. أعط التوكن اسماً: `telegram-bot-deploy`
4. اختر الصلاحيات: **repo** (كامل)
5. اضغط **"Generate token"**
6. **انسخ التوكن فوراً** (لن تراه مرة أخرى!)
7. استخدمه كـ password عند الـ push

## ✅ تم!

بعد نجاح الـ push، سيكون المشروع متاحاً على:
```
https://github.com/YOUR_USERNAME/telegram-ai-bot
```
