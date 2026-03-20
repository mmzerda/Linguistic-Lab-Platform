# 💎 Munajjam Pro (منجم)
> **The Intentional Framework for High-Precision Arabic Text Processing**

## 🛑 المعضلة: لماذا تفشل المشاريع الحالية؟
تعتمد معظم المكتبات البرمجية العربية (مثل `pyArabic`, `Tashaphyne`, وغيرها) على منطق **"التنظيف السطحي"**. بالنسبة لهذه الأدوات، فإن رموزاً مثل:
* **الألف الخنجرية** (`\u0670`)
* **الواو الصغيرة** (`\u06E5`)
* **رأس الخاء** (`\u06E2`)

هي مجرد "ضوضاء" (Noise) يتم حذفها أو تجاهلها. هذا "العمى التقني" يؤدي إلى:
1. **تدمير الرسم العثماني:** تحويل النص القرآني إلى نص عادي يفقد دلالته البنيوية.
2. **فقدان المعنى المقاصدي:** الرموز التي تعامل كزيادة هي في الحقيقة "محددات وظيفية" للمعنى.
3. **عدم استقرار البيانات:** معالجة النصوص التاريخية بأدوات عصرية يؤدي لنتائج صرفية مشوهة.

## ✨ الحل: كيف يصلح Munajjam هذا الفشل؟
**Munajjam Pro** لا يتعامل مع النص كـ "سلسلة حروف"، بل كـ **"بناء وظيفي"**. بفضل "نواة الإدراك" التي بنيناها، يمكن للمطورين الآن إصلاح قصور المكتبات الأخرى في سطر واحد فقط.

### قبل استخدام منجم (الكارثة):
```python
import pyarabic.araby as araby
text = "ذَٰلِكَ" 
print(araby.strip_tashkeel(text)) 
# المخرج: "ذلك" (ضاعت الألف الخنجرية، ضاعت الهوية البنيوية)
## Project Philosophy
GainInsight transcends the 'Just 2 Learn' model. We provide the architectural tools for linguistic and cognitive empowerment, merging classical logic with modern AI frameworks like Python and Docker.
