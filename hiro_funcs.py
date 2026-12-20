"""مولّد تلقائياً — مكتبة hiro لـ APL.

مكتبة hiro للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hiro، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HIRO_FUNCS = {
    "هيرو_باتشيس_تاريخ": "hiro.patches.Date",
    "هيرو_باتشيس_تاريخ_تودي": "hiro.patches.Date.today",
    "هيرو_باتشيس_تاريخ_ميتا": "hiro.patches.DateMeta",
    "هيرو_باتشيس_تاريخ_ووقت": "hiro.patches.Datetime",
    "هيرو_باتشيس_تاريخ_ووقت_ميتا": "hiro.patches.DatetimeMeta",
    "هيرو_باتشيس_تاريخ_ووقت_نو": "hiro.patches.Datetime.now",
    "هيرو_باتشيس_تاريخ_ووقت_وتكنو": "hiro.patches.Datetime.utcnow",
    "هيرو_كور_تيميلين": "hiro.core.Timeline",
    "هيرو_كور_تيميلين_ريسيت": "hiro.core.Timeline.reset",
    "هيرو_كور_تيميلين_ريويند": "hiro.core.Timeline.rewind",
    "هيرو_كور_تيميلين_سكال": "hiro.core.Timeline.scale",
    "هيرو_كور_تيميلين_فريز": "hiro.core.Timeline.freeze",
    "هيرو_كور_تيميلين_فوروارد": "hiro.core.Timeline.forward",
    "هيرو_كور_تيميلين_ونفريز": "hiro.core.Timeline.unfreeze",
    "هيرو_كور_سكاليد_ثريديد_رونير": "hiro.core.ScaledThreadedRunner",
    "هيرو_كور_سكاليد_ثريديد_رونير_اربط": "hiro.core.ScaledThreadedRunner.join",
    "هيرو_كور_سكاليد_ثريديد_رونير_هل_رونينج": "hiro.core.ScaledThreadedRunner.is_running",
    "هيرو_كور_سكاليد_رونير": "hiro.core.ScaledRunner",
    "هيرو_كور_سكاليد_رونير_جلب_ريسبونس": "hiro.core.ScaledRunner.get_response",
    "هيرو_كور_سكاليد_رونير_جلب_يكسيكوتيون_وقت": "hiro.core.ScaledRunner.get_execution_time",
    "هيرو_كور_سيجمينت": "hiro.core.Segment",
    "هيرو_كور_سيجمينت_كومبليت": "hiro.core.Segment.complete",
    "هيرو_كور_سيجمينت_كومبليت_ويث_خطأ": "hiro.core.Segment.complete_with_error",
    "هيرو_كور_شغّل_اسينك": "hiro.core.run_async",
    "هيرو_كور_شغّل_تزامن": "hiro.core.run_sync",
    "هيرو_كور_شغّل_ثريديد": "hiro.core.run_threaded",
    "هيرو_كور_مزخرف": "hiro.core.Decorator",
    "هيرو_وتيلس_تشينيد": "hiro.utils.chained",
    "هيرو_وتيلس_فرق_زمني_إلى_ثوانٍ": "hiro.utils.timedelta_to_seconds",
    "هيرو_وتيلس_وقت_ين_ثوانٍ": "hiro.utils.time_in_seconds",
    "هيرو_يرورس_سيجمينت_نوت_كومبليت": "hiro.errors.SegmentNotComplete",
    "هيرو_يرورس_وقت_اوتوف_باوندس": "hiro.errors.TimeOutofBounds",
    "هيرو_يرورس_ينفاليد_نوع_خطأ": "hiro.errors.InvalidTypeError",
}

HIRO_CONSTS = {
}

IMPORT_MODULES = ['hiro', 'hiro.core', 'hiro.errors', 'hiro.patches', 'hiro.utils']
IMPORT_CHECK = r"(?<![\w.])(?:hiro)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HIRO_HELP = [
    "# hiro - مكتبة hiro للغة APL",
]

_HIRO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hiro_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HIRO_CONSTS:
        return HIRO_CONSTS[word]
    if word in HIRO_FUNCS:
        return HIRO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HIRO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HIRO_TOKEN.sub(_hiro_replace, text)
