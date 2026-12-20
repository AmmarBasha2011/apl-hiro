# مكتبة hiro للغة APL

مكتبة hiro للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `hiro`.

## التثبيت

```
عمار مكتبة تحميل hiro
```

أو من داخل مشروعك:

```apl
استورد hiro
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `hiro`، فلازم تكون متسطبة:

```
pip install hiro
```

## الكلمات اللي بتضيفها

**33 عنصراً عربياً** (الدوال: 33، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هيرو_باتشيس_تاريخ` | `hiro.patches.Date` | دالة |
| `هيرو_باتشيس_تاريخ_تودي` | `hiro.patches.Date.today` | دالة |
| `هيرو_باتشيس_تاريخ_ميتا` | `hiro.patches.DateMeta` | دالة |
| `هيرو_باتشيس_تاريخ_ووقت` | `hiro.patches.Datetime` | دالة |
| `هيرو_باتشيس_تاريخ_ووقت_ميتا` | `hiro.patches.DatetimeMeta` | دالة |
| `هيرو_باتشيس_تاريخ_ووقت_نو` | `hiro.patches.Datetime.now` | دالة |
| `هيرو_باتشيس_تاريخ_ووقت_وتكنو` | `hiro.patches.Datetime.utcnow` | دالة |
| `هيرو_كور_تيميلين` | `hiro.core.Timeline` | دالة |
| `هيرو_كور_تيميلين_ريسيت` | `hiro.core.Timeline.reset` | دالة |
| `هيرو_كور_تيميلين_ريويند` | `hiro.core.Timeline.rewind` | دالة |
| `هيرو_كور_تيميلين_سكال` | `hiro.core.Timeline.scale` | دالة |
| `هيرو_كور_تيميلين_فريز` | `hiro.core.Timeline.freeze` | دالة |
| `هيرو_كور_تيميلين_فوروارد` | `hiro.core.Timeline.forward` | دالة |
| `هيرو_كور_تيميلين_ونفريز` | `hiro.core.Timeline.unfreeze` | دالة |
| `هيرو_كور_سكاليد_ثريديد_رونير` | `hiro.core.ScaledThreadedRunner` | دالة |
| `هيرو_كور_سكاليد_ثريديد_رونير_اربط` | `hiro.core.ScaledThreadedRunner.join` | دالة |
| `هيرو_كور_سكاليد_ثريديد_رونير_هل_رونينج` | `hiro.core.ScaledThreadedRunner.is_running` | دالة |
| `هيرو_كور_سكاليد_رونير` | `hiro.core.ScaledRunner` | دالة |
| `هيرو_كور_سكاليد_رونير_جلب_ريسبونس` | `hiro.core.ScaledRunner.get_response` | دالة |
| `هيرو_كور_سكاليد_رونير_جلب_يكسيكوتيون_وقت` | `hiro.core.ScaledRunner.get_execution_time` | دالة |
| `هيرو_كور_سيجمينت` | `hiro.core.Segment` | دالة |
| `هيرو_كور_سيجمينت_كومبليت` | `hiro.core.Segment.complete` | دالة |
| `هيرو_كور_سيجمينت_كومبليت_ويث_خطأ` | `hiro.core.Segment.complete_with_error` | دالة |
| `هيرو_كور_شغّل_اسينك` | `hiro.core.run_async` | دالة |
| `هيرو_كور_شغّل_تزامن` | `hiro.core.run_sync` | دالة |
| `هيرو_كور_شغّل_ثريديد` | `hiro.core.run_threaded` | دالة |
| `هيرو_كور_مزخرف` | `hiro.core.Decorator` | دالة |
| `هيرو_وتيلس_تشينيد` | `hiro.utils.chained` | دالة |
| `هيرو_وتيلس_فرق_زمني_إلى_ثوانٍ` | `hiro.utils.timedelta_to_seconds` | دالة |
| `هيرو_وتيلس_وقت_ين_ثوانٍ` | `hiro.utils.time_in_seconds` | دالة |
| `هيرو_يرورس_سيجمينت_نوت_كومبليت` | `hiro.errors.SegmentNotComplete` | دالة |
| `هيرو_يرورس_وقت_اوتوف_باوندس` | `hiro.errors.TimeOutofBounds` | دالة |
| `هيرو_يرورس_ينفاليد_نوع_خطأ` | `hiro.errors.InvalidTypeError` | دالة |
