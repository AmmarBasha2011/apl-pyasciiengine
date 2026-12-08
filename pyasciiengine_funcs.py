"""مولّد تلقائياً — مكتبة pyasciiengine لـ APL.

مكتبة pyAsciiEngine للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyAsciiEngine، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYASCIIENGINE_FUNCS = {
    "بي_اسي_ينجين_ينجين_انتشورس": "pyAsciiEngine.engine.Anchors",
    "بي_اسي_ينجين_ينجين_رينبو": "pyAsciiEngine.engine.rainbow",
    "بي_اسي_ينجين_ينجين_ستيليس": "pyAsciiEngine.engine.Styles",
    "بي_اسي_ينجين_ينجين_سيمبول": "pyAsciiEngine.engine.Symbol",
    "بي_اسي_ينجين_ينجين_سيمبول_دراو": "pyAsciiEngine.engine.Symbol.draw",
    "بي_اسي_ينجين_ينجين_كولورس": "pyAsciiEngine.engine.Colors",
    "بي_اسي_ينجين_ينجين_كونسول_سكرين": "pyAsciiEngine.engine.ConsoleScreen",
    "بي_اسي_ينجين_ينجين_كونسول_سكرين_امسح": "pyAsciiEngine.engine.ConsoleScreen.clear",
    "بي_اسي_ينجين_ينجين_كونسول_سكرين_انتظار_مفتاح": "pyAsciiEngine.engine.ConsoleScreen.wait_key",
    "بي_اسي_ينجين_ينجين_كونسول_سكرين_بوردير": "pyAsciiEngine.engine.ConsoleScreen.border",
    "بي_اسي_ينجين_ينجين_كونسول_سكرين_بيب": "pyAsciiEngine.engine.ConsoleScreen.beep",
    "بي_اسي_ينجين_ينجين_كونسول_سكرين_جلب_أقصى_كوردس": "pyAsciiEngine.engine.ConsoleScreen.get_max_coords",
    "بي_اسي_ينجين_ينجين_كونسول_سكرين_جلب_سيزيس": "pyAsciiEngine.engine.ConsoleScreen.get_sizes",
    "بي_اسي_ينجين_ينجين_كونسول_سكرين_جلب_مفتاح": "pyAsciiEngine.engine.ConsoleScreen.get_key",
    "بي_اسي_ينجين_ينجين_كونسول_سكرين_جلب_هيغت": "pyAsciiEngine.engine.ConsoleScreen.get_height",
    "بي_اسي_ينجين_ينجين_كونسول_سكرين_جلب_ويدث": "pyAsciiEngine.engine.ConsoleScreen.get_width",
    "بي_اسي_ينجين_ينجين_كونسول_سكرين_حدّث": "pyAsciiEngine.engine.ConsoleScreen.update",
    "بي_اسي_ينجين_ينجين_كونسول_سكرين_دراو_ريكتانجل": "pyAsciiEngine.engine.ConsoleScreen.draw_rectangle",
    "بي_اسي_ينجين_ينجين_كونسول_سكرين_دراو_سيركل": "pyAsciiEngine.engine.ConsoleScreen.draw_circle",
    "بي_اسي_ينجين_ينجين_كونسول_سكرين_ضبط_سيمبول": "pyAsciiEngine.engine.ConsoleScreen.setSymbol",
    "بي_اسي_ينجين_ينجين_كونسول_سكرين_ضبط_سيمبول_وبج": "pyAsciiEngine.engine.ConsoleScreen.set_symbol_obj",
    "بي_اسي_ينجين_ينجين_كونسول_سكرين_ضبط_كول_كتر": "pyAsciiEngine.engine.ConsoleScreen.set_col_ctr",
    "بي_اسي_ينجين_ينجين_كونسول_سكرين_ضبط_نص": "pyAsciiEngine.engine.ConsoleScreen.set_str",
    "بي_اسي_ينجين_ينجين_كونسول_سكرين_ضبط_نص_2": "pyAsciiEngine.engine.ConsoleScreen.set_text",
    "بي_اسي_ينجين_ينجين_كونسول_سكرين_فلاش": "pyAsciiEngine.engine.ConsoleScreen.flash",
    "بي_اسي_ينجين_ينجين_كونسول_سكرين_كويت": "pyAsciiEngine.engine.ConsoleScreen.quit",
    "بي_اسي_ينجين_ينجين_مين": "pyAsciiEngine.engine.main",
    "بي_اسي_ينجين_ينجين_نص_ستيل": "pyAsciiEngine.engine.TextStyle",
    "بي_اسي_ينجين_ينجين_نص_ستيل_جلب_بيريد": "pyAsciiEngine.engine.TextStyle.get_paired",
    "بي_اسي_ينجين_ينجين_نص_ستيل_جلب_زوج_يد": "pyAsciiEngine.engine.TextStyle.get_pair_id",
}

PYASCIIENGINE_CONSTS = {
    "بي_اسي_ينجين_ينجين_انتشورس_DOWN_انتشور": "pyAsciiEngine.engine.Anchors.DOWN_ANCHOR",
    "بي_اسي_ينجين_ينجين_انتشورس_LEFT_انتشور": "pyAsciiEngine.engine.Anchors.LEFT_ANCHOR",
    "بي_اسي_ينجين_ينجين_انتشورس_RIGHT_انتشور": "pyAsciiEngine.engine.Anchors.RIGHT_ANCHOR",
    "بي_اسي_ينجين_ينجين_انتشورس_UP_انتشور": "pyAsciiEngine.engine.Anchors.UP_ANCHOR",
    "بي_اسي_ينجين_ينجين_انتشورس_افتراضي_X_انتشور": "pyAsciiEngine.engine.Anchors.DEFAULT_X_ANCHOR",
    "بي_اسي_ينجين_ينجين_انتشورس_افتراضي_Y_انتشور": "pyAsciiEngine.engine.Anchors.DEFAULT_Y_ANCHOR",
    "بي_اسي_ينجين_ينجين_انتشورس_سينتير_X_انتشور": "pyAsciiEngine.engine.Anchors.CENTER_X_ANCHOR",
    "بي_اسي_ينجين_ينجين_انتشورس_سينتير_Y_انتشور": "pyAsciiEngine.engine.Anchors.CENTER_Y_ANCHOR",
    "بي_اسي_ينجين_ينجين_ستيليس_BLINK": "pyAsciiEngine.engine.Styles.BLINK",
    "بي_اسي_ينجين_ينجين_ستيليس_BOLD": "pyAsciiEngine.engine.Styles.BOLD",
    "بي_اسي_ينجين_ينجين_ستيليس_DIM": "pyAsciiEngine.engine.Styles.DIM",
    "بي_اسي_ينجين_ينجين_ستيليس_LEFT": "pyAsciiEngine.engine.Styles.LEFT",
    "بي_اسي_ينجين_ينجين_ستيليس_RIGHT": "pyAsciiEngine.engine.Styles.RIGHT",
    "بي_اسي_ينجين_ينجين_ستيليس_TOP": "pyAsciiEngine.engine.Styles.TOP",
    "بي_اسي_ينجين_ينجين_ستيليس_اعكس": "pyAsciiEngine.engine.Styles.REVERSE",
    "بي_اسي_ينجين_ينجين_ستيليس_التشارسيت": "pyAsciiEngine.engine.Styles.ALTCHARSET",
    "بي_اسي_ينجين_ينجين_ستيليس_بروتيكت": "pyAsciiEngine.engine.Styles.PROTECT",
    "بي_اسي_ينجين_ينجين_ستيليس_ستانداوت": "pyAsciiEngine.engine.Styles.STANDOUT",
    "بي_اسي_ينجين_ينجين_ستيليس_نورمال": "pyAsciiEngine.engine.Styles.NORMAL",
    "بي_اسي_ينجين_ينجين_ستيليس_هوريزونتال": "pyAsciiEngine.engine.Styles.HORIZONTAL",
    "بي_اسي_ينجين_ينجين_ستيليس_ونديرلين": "pyAsciiEngine.engine.Styles.UNDERLINE",
    "بي_اسي_ينجين_ينجين_كولورس_BLACK": "pyAsciiEngine.engine.Colors.BLACK",
    "بي_اسي_ينجين_ينجين_كولورس_BLUE": "pyAsciiEngine.engine.Colors.BLUE",
    "بي_اسي_ينجين_ينجين_كولورس_CYAN": "pyAsciiEngine.engine.Colors.CYAN",
    "بي_اسي_ينجين_ينجين_كولورس_GREEN": "pyAsciiEngine.engine.Colors.GREEN",
    "بي_اسي_ينجين_ينجين_كولورس_RED": "pyAsciiEngine.engine.Colors.RED",
    "بي_اسي_ينجين_ينجين_كولورس_WHITE": "pyAsciiEngine.engine.Colors.WHITE",
    "بي_اسي_ينجين_ينجين_كولورس_ماجينتا": "pyAsciiEngine.engine.Colors.MAGENTA",
    "بي_اسي_ينجين_ينجين_كولورس_يلو": "pyAsciiEngine.engine.Colors.YELLOW",
}

IMPORT_MODULES = ['pyAsciiEngine', 'pyAsciiEngine.engine']
IMPORT_CHECK = r"(?<![\w.])(?:pyAsciiEngine)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYASCIIENGINE_HELP = [
    "# pyasciiengine - مكتبة pyAsciiEngine للغة APL",
]

_PYASCIIENGINE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyasciiengine_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYASCIIENGINE_CONSTS:
        return PYASCIIENGINE_CONSTS[word]
    if word in PYASCIIENGINE_FUNCS:
        return PYASCIIENGINE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYASCIIENGINE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYASCIIENGINE_TOKEN.sub(_pyasciiengine_replace, text)
