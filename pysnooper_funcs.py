"""مولّد تلقائياً — مكتبة pysnooper لـ APL.

مكتبة pysnooper للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pysnooper، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSNOOPER_FUNCS = {
    "بيسنوبير_بيكومبات_فرق_زمني_بارس": "pysnooper.pycompat.timedelta_parse",
    "بيسنوبير_بيكومبات_فرق_زمني_فورمات": "pysnooper.pycompat.timedelta_format",
    "بيسنوبير_تراسير_تراسير": "pysnooper.tracer.Tracer",
    "بيسنوبير_تراسير_تراسير_اكتب": "pysnooper.tracer.Tracer.write",
    "بيسنوبير_تراسير_تراسير_تراك": "pysnooper.tracer.Tracer.trace",
    "بيسنوبير_تراسير_تراسير_ضبط_ثريد_معلومات_بادينج": "pysnooper.tracer.Tracer.set_thread_info_padding",
    "بيسنوبير_تراسير_جلب_اكتب_فونكتيون": "pysnooper.tracer.get_write_function",
    "بيسنوبير_تراسير_جلب_لوكال_ريبرس": "pysnooper.tracer.get_local_reprs",
    "بيسنوبير_تراسير_جلب_مسار_اند_ساورك_فروم_فرام": "pysnooper.tracer.get_path_and_source_from_frame",
    "بيسنوبير_تراسير_ملف_وريتير": "pysnooper.tracer.FileWriter",
    "بيسنوبير_تراسير_ملف_وريتير_اكتب": "pysnooper.tracer.FileWriter.write",
    "بيسنوبير_تراسير_ونافيلابل_ساورك": "pysnooper.tracer.UnavailableSource",
    "بيسنوبير_فاريابليس_أساس_فاريابل": "pysnooper.variables.BaseVariable",
    "بيسنوبير_فاريابليس_أساس_فاريابل_عناصر": "pysnooper.variables.BaseVariable.items",
    "بيسنوبير_فاريابليس_اترس": "pysnooper.variables.Attrs",
    "بيسنوبير_فاريابليس_كومون_فاريابل": "pysnooper.variables.CommonVariable",
    "بيسنوبير_فاريابليس_مفاتيح": "pysnooper.variables.Keys",
    "بيسنوبير_فاريابليس_نيدس_بارينثيسيس": "pysnooper.variables.needs_parentheses",
    "بيسنوبير_فاريابليس_يكسبلودينج": "pysnooper.variables.Exploding",
    "بيسنوبير_فاريابليس_ينديسيس": "pysnooper.variables.Indices",
    "بيسنوبير_وتيلس_ترونكات": "pysnooper.utils.truncate",
    "بيسنوبير_وتيلس_جلب_ريبر_فونكتيون": "pysnooper.utils.get_repr_function",
    "بيسنوبير_وتيلس_جلب_شورتيش_ريبر": "pysnooper.utils.get_shortish_repr",
    "بيسنوبير_وتيلس_شيتكود": "pysnooper.utils.shitcode",
    "بيسنوبير_وتيلس_نورماليز_ريبر": "pysnooper.utils.normalize_repr",
    "بيسنوبير_وتيلس_وريتابل_تدفق": "pysnooper.utils.WritableStream",
    "بيسنوبير_وتيلس_وريتابل_تدفق_اكتب": "pysnooper.utils.WritableStream.write",
    "بيسنوبير_وتيلس_ينسور_صف": "pysnooper.utils.ensure_tuple",
}

PYSNOOPER_CONSTS = {
    "بيسنوبير_بيكومبات_PY2": "pysnooper.pycompat.PY2",
    "بيسنوبير_بيكومبات_PY3": "pysnooper.pycompat.PY3",
    "بيسنوبير_تراسير_ديسابليد": "pysnooper.tracer.DISABLED",
}

IMPORT_MODULES = ['pysnooper', 'pysnooper.pycompat', 'pysnooper.tracer', 'pysnooper.utils', 'pysnooper.variables']
IMPORT_CHECK = r"(?<![\w.])(?:pysnooper)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSNOOPER_HELP = [
    "# pysnooper - مكتبة pysnooper للغة APL",
]

_PYSNOOPER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pysnooper_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSNOOPER_CONSTS:
        return PYSNOOPER_CONSTS[word]
    if word in PYSNOOPER_FUNCS:
        return PYSNOOPER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSNOOPER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSNOOPER_TOKEN.sub(_pysnooper_replace, text)
