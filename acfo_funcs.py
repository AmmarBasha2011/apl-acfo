"""مولّد تلقائياً — مكتبة acfo لـ APL.

مكتبة acfo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية acfo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ACFO_FUNCS = {
    "اكفو_اكفو_ACFO": "acfo.acfo.ACFO",
    "اكفو_اكفو_ACFO_بارس_كود": "acfo.acfo.ACFO.parse_code",
    "اكفو_اكفو_ACFO_مونيتور_يكسيكوتيون": "acfo.acfo.ACFO.monitor_execution",
    "اكفو_اكفو_ACFO_وبتيميز": "acfo.acfo.ACFO.optimize",
    "اكفو_اكفو_ACFO_يكسيكوت_وبتيميزيد": "acfo.acfo.ACFO.execute_optimized",
}

ACFO_CONSTS = {
}

IMPORT_MODULES = ['acfo', 'acfo.acfo']
IMPORT_CHECK = r"(?<![\w.])(?:acfo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ACFO_HELP = [
    "# acfo - مكتبة acfo للغة APL",
]

_ACFO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _acfo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ACFO_CONSTS:
        return ACFO_CONSTS[word]
    if word in ACFO_FUNCS:
        return ACFO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ACFO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ACFO_TOKEN.sub(_acfo_replace, text)
