"""مولّد تلقائياً — مكتبة clang_tidy لـ APL.

مكتبة clang_tidy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية clang_tidy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLANG_TIDY_FUNCS = {
    "كلانج_تيدي_جلب_يكسيكوتابل": "clang_tidy.get_executable",
    "كلانج_تيدي_شغّل_كلانج_تيدي": "clang_tidy.run_clang_tidy",
    "كلانج_تيدي_كلانج_ابلي_ريبلاسيمينتس": "clang_tidy.clang_apply_replacements",
    "كلانج_تيدي_كلانج_تيدي": "clang_tidy.clang_tidy",
    "كلانج_تيدي_كلانج_تيدي_ديف": "clang_tidy.clang_tidy_diff",
}

CLANG_TIDY_CONSTS = {
}

IMPORT_MODULES = ['clang_tidy']
IMPORT_CHECK = r"(?<![\w.])(?:clang_tidy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLANG_TIDY_HELP = [
    "# clang_tidy - مكتبة clang_tidy للغة APL",
]

_CLANG_TIDY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _clang_tidy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLANG_TIDY_CONSTS:
        return CLANG_TIDY_CONSTS[word]
    if word in CLANG_TIDY_FUNCS:
        return CLANG_TIDY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLANG_TIDY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLANG_TIDY_TOKEN.sub(_clang_tidy_replace, text)
