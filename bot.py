#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
بوت تيليجرام مدعوم بالذكاء الاصطناعي
يستخدم OpenAI API (مجاني) للرد على الرسائل
"""

import os
import logging
from typing import Dict
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from openai import OpenAI
from dotenv import load_dotenv

# تحميل المتغيرات البيئية
load_dotenv()

# إعداد السجلات
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# إعداد OpenAI (يستخدم API مجاني متوافق مع OpenAI)
client = OpenAI()

# تخزين سياق المحادثة لكل مستخدم
user_conversations: Dict[int, list] = {}

# الحد الأقصى لعدد الرسائل في السياق
MAX_CONTEXT_MESSAGES = 10


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """معالج أمر /start"""
    user = update.effective_user
    welcome_message = f"""
مرحباً {user.mention_html()}! 👋

أنا بوت ذكاء اصطناعي متقدم، يمكنني مساعدتك في:
• الإجابة على أسئلتك
• كتابة النصوص والمقالات
• الترجمة بين اللغات
• حل المسائل الرياضية
• البرمجة والتقنية
• وأي شيء آخر تحتاجه!

فقط أرسل لي رسالتك وسأرد عليك فوراً 🚀

الأوامر المتاحة:
/start - بدء المحادثة
/clear - مسح سياق المحادثة
/help - عرض المساعدة
"""
    await update.message.reply_html(welcome_message)
    
    # مسح السياق السابق للمستخدم
    user_id = update.effective_user.id
    user_conversations[user_id] = []


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """معالج أمر /help"""
    help_message = """
📚 **دليل الاستخدام:**

**الأوامر الأساسية:**
• /start - بدء محادثة جديدة
• /clear - مسح سياق المحادثة الحالية
• /help - عرض هذه المساعدة

**كيفية الاستخدام:**
فقط أرسل رسالة نصية عادية وسأرد عليك!

**أمثلة:**
• "ما هي عاصمة فرنسا؟"
• "اكتب لي قصة قصيرة عن الفضاء"
• "ساعدني في حل هذه المعادلة: 2x + 5 = 15"
• "ترجم 'Hello World' إلى العربية"

**ملاحظة:**
البوت يحتفظ بسياق المحادثة، لذا يمكنك طرح أسئلة متتابعة.
استخدم /clear لبدء محادثة جديدة.
"""
    await update.message.reply_text(help_message)


async def clear_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """معالج أمر /clear لمسح سياق المحادثة"""
    user_id = update.effective_user.id
    user_conversations[user_id] = []
    await update.message.reply_text("✅ تم مسح سياق المحادثة. يمكنك بدء محادثة جديدة الآن!")


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """معالج الرسائل النصية"""
    user_id = update.effective_user.id
    user_message = update.message.text
    
    # إرسال إشعار بأن البوت يكتب
    await update.message.chat.send_action("typing")
    
    try:
        # إنشاء أو استرجاع سياق المحادثة
        if user_id not in user_conversations:
            user_conversations[user_id] = []
        
        # إضافة رسالة المستخدم إلى السياق
        user_conversations[user_id].append({
            "role": "user",
            "content": user_message
        })
        
        # الحفاظ على عدد محدود من الرسائل في السياق
        if len(user_conversations[user_id]) > MAX_CONTEXT_MESSAGES:
            user_conversations[user_id] = user_conversations[user_id][-MAX_CONTEXT_MESSAGES:]
        
        # إعداد الرسائل للإرسال إلى API
        messages = [
            {
                "role": "system",
                "content": "أنت مساعد ذكي ومفيد. تجيب على الأسئلة بشكل دقيق ومفصل باللغة العربية أو اللغة التي يستخدمها المستخدم. كن ودوداً ومحترماً."
            }
        ] + user_conversations[user_id]
        
        # استدعاء OpenAI API
        response = client.chat.completions.create(
            model="gpt-4.1-mini",  # نموذج مجاني متاح
            messages=messages,
            temperature=0.7,
            max_tokens=2000
        )
        
        # استخراج الرد
        ai_response = response.choices[0].message.content
        
        # إضافة رد البوت إلى السياق
        user_conversations[user_id].append({
            "role": "assistant",
            "content": ai_response
        })
        
        # إرسال الرد للمستخدم
        await update.message.reply_text(ai_response)
        
    except Exception as e:
        logger.error(f"خطأ في معالجة الرسالة: {e}")
        error_message = "⚠️ عذراً، حدث خطأ أثناء معالجة رسالتك. يرجى المحاولة مرة أخرى."
        await update.message.reply_text(error_message)


async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """معالج الأخطاء العام"""
    logger.error(f"حدث خطأ: {context.error}")


def main() -> None:
    """الدالة الرئيسية لتشغيل البوت"""
    # الحصول على توكن البوت
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    
    if not token:
        logger.error("لم يتم العثور على TELEGRAM_BOT_TOKEN في المتغيرات البيئية!")
        return
    
    # إنشاء التطبيق
    application = Application.builder().token(token).build()
    
    # إضافة معالجات الأوامر
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("clear", clear_command))
    
    # إضافة معالج الرسائل النصية
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # إضافة معالج الأخطاء
    application.add_error_handler(error_handler)
    
    # بدء البوت
    logger.info("🚀 البوت يعمل الآن...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
