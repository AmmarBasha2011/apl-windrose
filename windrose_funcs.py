"""مولّد تلقائياً — مكتبة windrose لـ APL.

مكتبة windrose للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية windrose، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WINDROSE_FUNCS = {
    "ويندروس_ويندروس_بلوت_ويندروس": "windrose.windrose.plot_windrose",
    "ويندروس_ويندروس_بلوت_ويندروس_دف": "windrose.windrose.plot_windrose_df",
    "ويندروس_ويندروس_بلوت_ويندروس_نب": "windrose.windrose.plot_windrose_np",
    "ويندروس_ويندروس_كلين": "windrose.windrose.clean",
    "ويندروس_ويندروس_كلين_دف": "windrose.windrose.clean_df",
    "ويندروس_ويندروس_هيستوجرام": "windrose.windrose.histogram",
    "ويندروس_ويندروس_وربار": "windrose.windrose.wrbar",
    "ويندروس_ويندروس_وربدف": "windrose.windrose.wrpdf",
    "ويندروس_ويندروس_وربوكس": "windrose.windrose.wrbox",
    "ويندروس_ويندروس_ورسكاتير": "windrose.windrose.wrscatter",
    "ويندروس_ويندروس_وركونتاور": "windrose.windrose.wrcontour",
    "ويندروس_ويندروس_وركونتاورف": "windrose.windrose.wrcontourf",
    "ويندروس_ويندروس_ويند_اكسيس": "windrose.windrose.WindAxes",
    "ويندروس_ويندروس_ويند_اكسيس_بدف": "windrose.windrose.WindAxes.pdf",
    "ويندروس_ويندروس_ويند_اكسيس_ضبط": "windrose.windrose.WindAxes.set",
    "ويندروس_ويندروس_ويند_اكسيس_فاكتوري": "windrose.windrose.WindAxesFactory",
    "ويندروس_ويندروس_ويند_اكسيس_فاكتوري_إنشاء": "windrose.windrose.WindAxesFactory.create",
    "ويندروس_ويندروس_ويند_اكسيس_فروم_اكس": "windrose.windrose.WindAxes.from_ax",
    "ويندروس_ويندروس_ويندروس_اكسيس": "windrose.windrose.WindroseAxes",
    "ويندروس_ويندروس_ويندروس_اكسيس_امسح": "windrose.windrose.WindroseAxes.clear",
    "ويندروس_ويندروس_ويندروس_اكسيس_بار": "windrose.windrose.WindroseAxes.bar",
    "ويندروس_ويندروس_ويندروس_اكسيس_بوكس": "windrose.windrose.WindroseAxes.box",
    "ويندروس_ويندروس_ويندروس_اكسيس_ضبط": "windrose.windrose.WindroseAxes.set",
    "ويندروس_ويندروس_ويندروس_اكسيس_ضبط_رادي_انجل": "windrose.windrose.WindroseAxes.set_radii_angle",
    "ويندروس_ويندروس_ويندروس_اكسيس_ضبط_ليجيند": "windrose.windrose.WindroseAxes.set_legend",
    "ويندروس_ويندروس_ويندروس_اكسيس_فروم_اكس": "windrose.windrose.WindroseAxes.from_ax",
    "ويندروس_ويندروس_ويندروس_اكسيس_كونتاور": "windrose.windrose.WindroseAxes.contour",
    "ويندروس_ويندروس_ويندروس_اكسيس_كونتاورف": "windrose.windrose.WindroseAxes.contourf",
    "ويندروس_ويندروس_ويندروس_اكسيس_ليجيند": "windrose.windrose.WindroseAxes.legend",
}

WINDROSE_CONSTS = {
    "ويندروس_DPI_افتراضي": "windrose.DPI_DEFAULT",
    "ويندروس_ويندروس_DIR_افتراضي": "windrose.windrose.DIR_DEFAULT",
    "ويندروس_ويندروس_DPI_افتراضي": "windrose.windrose.DPI_DEFAULT",
    "ويندروس_ويندروس_VAR_افتراضي": "windrose.windrose.VAR_DEFAULT",
    "ويندروس_ويندروس_ZBASE": "windrose.windrose.ZBASE",
}

IMPORT_MODULES = ['windrose', 'windrose.windrose']
IMPORT_CHECK = r"(?<![\w.])(?:windrose)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WINDROSE_HELP = [
    "# windrose - مكتبة windrose للغة APL",
]

_WINDROSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _windrose_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WINDROSE_CONSTS:
        return WINDROSE_CONSTS[word]
    if word in WINDROSE_FUNCS:
        return WINDROSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WINDROSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WINDROSE_TOKEN.sub(_windrose_replace, text)
