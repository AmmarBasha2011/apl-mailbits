"""مولّد تلقائياً — مكتبة mailbits لـ APL.

مكتبة mailbits للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mailbits، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MAILBITS_FUNCS = {
    "ميلبيتس_ميسك_بارس_ادريس": "mailbits.misc.parse_address",
    "ميلبيتس_ميسك_بارس_ادريسيس": "mailbits.misc.parse_addresses",
    "ميلبيتس_ميسك_بارس_هيدير": "mailbits.misc.parse_header",
    "ميلبيتس_ميسك_ريسيبينت_ادريسيس": "mailbits.misc.recipient_addresses",
    "ميلبيتس_ميسك_فورمات_ادريسيس": "mailbits.misc.format_addresses",
    "ميلبيتس_ميسك_كونتينت_نوع": "mailbits.misc.ContentType",
    "ميلبيتس_ميسك_كونتينت_نوع_بارس": "mailbits.misc.ContentType.parse",
    "ميلبيتس_ميسك_ميساج_2_يميل": "mailbits.misc.message2email",
    "ميلبيتس_ميسك_يدنا_ادريس": "mailbits.misc.idna_address",
}

MAILBITS_CONSTS = {
}

IMPORT_MODULES = ['mailbits', 'mailbits.email2dict', 'mailbits.misc']
IMPORT_CHECK = r"(?<![\w.])(?:mailbits)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MAILBITS_HELP = [
    "# mailbits - مكتبة mailbits للغة APL",
]

_MAILBITS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mailbits_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MAILBITS_CONSTS:
        return MAILBITS_CONSTS[word]
    if word in MAILBITS_FUNCS:
        return MAILBITS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MAILBITS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MAILBITS_TOKEN.sub(_mailbits_replace, text)
