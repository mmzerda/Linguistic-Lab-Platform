import sys
import os

# إضافة المسارات لضمان أن بايثون يرى المجلدات
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), 'core')))

from core.input_handler import InputHandler
from core.engine import MunajjamEngine

def start_munajjam():
    print("🌟 بدء عملية التحقق من النظام...")
    
    # 1. تشغيل المحرك (العقل)
    engine = MunajjamEngine()
    
    # 2. تشغيل الحساس (الأذن) وربطه بـ event0
    handler = InputHandler('/dev/input/event0')
    
    if handler.device:
        print("🔗 تم ربط الحساس بالمحرك بنجاح.")
        # 3. الربط: هنا نمرر وظيفة المعالجة من المحرك إلى الحساس
        # هذا هو السطر الذي سيحل خطأ TypeError
        handler.listen(engine.process_key) 
    else:
        print("❌ فشل الربط: الحساس غير متصل.")

if __name__ == "__main__":
    try:
        start_munajjam()
    except KeyboardInterrupt:
        print("\n👋 إغلاق آمن لنظام منجم.")
        sys.exit(0)