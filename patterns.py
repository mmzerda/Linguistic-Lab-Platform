# ~/mc/core/patterns.py
import re
from core.constants import SMALL_ALEF, SMALL_WAW, SMALL_YEH

class MunajjamPatterns:
    """
    هنا نضع الأنماط التي تعجز المشاريع الصغيرة عن رؤيتها.
    استخدام Regex هنا ليس للحذف، بل للتمحيص.
    """
    
    # نمط الحروف 'الصغيرة' التي غالباً ما تحذفها الأدوات الأخرى بالخطأ
    STRUCTURAL_MARKS = f"[{SMALL_ALEF}{SMALL_WAW}{SMALL_YEH}]"
    
    # نمط الكلمة التي تحتوي على 'رسم عثماني' وتحتاج حماية خاصة
    QURANIC_CORE = re.compile(rf"\w+{STRUCTURAL_MARKS}\w*")
    
    # نمط التنوين المتتابع (الذي يختلف عن التنوين المتراكب في المعنى المقاصدي)
    SEQUENTIAL_TANWEEN = re.compile(r"[\u064B\u064C\u064D]{2}")

    @staticmethod
    def is_complex_structure(text):
        """تحقق ما إذا كان النص يحتاج لتدخل Munajjam أم يكفيه الأدوات العادية"""
        if MunajjamPatterns.QURANIC_CORE.search(text):
            return True
        return False