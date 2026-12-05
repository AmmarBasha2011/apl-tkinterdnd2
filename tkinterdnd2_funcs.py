"""مولّد تلقائياً — مكتبة tkinterdnd2 لـ APL.

مكتبة tkinterdnd2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tkinterdnd2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TKINTERDND2_FUNCS = {
    "تكينتيردند_2_تكينتير_دن_D_تك": "tkinterdnd2.TkinterDnD.Tk",
    "تكينتيردند_2_تكينتير_دن_D_دن_D_غلاف": "tkinterdnd2.TkinterDnD.DnDWrapper",
    "تكينتيردند_2_تكينتير_دن_D_دن_D_غلاف_أسقط_تارجيت_ريجيستير": "tkinterdnd2.TkinterDnD.DnDWrapper.drop_target_register",
    "تكينتيردند_2_تكينتير_دن_D_دن_D_غلاف_أسقط_تارجيت_ونريجيستير": "tkinterdnd2.TkinterDnD.DnDWrapper.drop_target_unregister",
    "تكينتيردند_2_تكينتير_دن_D_دن_D_غلاف_بلاتفورم_سبيسيفيك_أنواع": "tkinterdnd2.TkinterDnD.DnDWrapper.platform_specific_types",
    "تكينتيردند_2_تكينتير_دن_D_دن_D_غلاف_بلاتفورم_ينديبيندينت_أنواع": "tkinterdnd2.TkinterDnD.DnDWrapper.platform_independent_types",
    "تكينتيردند_2_تكينتير_دن_D_دن_D_غلاف_جلب_دروبفيل_تيمبدير": "tkinterdnd2.TkinterDnD.DnDWrapper.get_dropfile_tempdir",
    "تكينتيردند_2_تكينتير_دن_D_دن_D_غلاف_دراج_ساورك_ريجيستير": "tkinterdnd2.TkinterDnD.DnDWrapper.drag_source_register",
    "تكينتيردند_2_تكينتير_دن_D_دن_D_غلاف_دراج_ساورك_ونريجيستير": "tkinterdnd2.TkinterDnD.DnDWrapper.drag_source_unregister",
    "تكينتيردند_2_تكينتير_دن_D_دن_D_غلاف_دند_بيند": "tkinterdnd2.TkinterDnD.DnDWrapper.dnd_bind",
    "تكينتيردند_2_تكينتير_دن_D_دن_D_غلاف_ضبط_دروبفيل_تيمبدير": "tkinterdnd2.TkinterDnD.DnDWrapper.set_dropfile_tempdir",
    "تكينتيردند_2_تكينتير_دن_D_دن_D_يفينت": "tkinterdnd2.TkinterDnD.DnDEvent",
    "تكينتيردند_2_تكينتير_دن_D_ريكوير": "tkinterdnd2.TkinterDnD.require",
}

TKINTERDND2_CONSTS = {
    "تكينتيردند_2_ASK": "tkinterdnd2.ASK",
    "تكينتيردند_2_CF_HDROP": "tkinterdnd2.CF_HDROP",
    "تكينتيردند_2_CF_TEXT": "tkinterdnd2.CF_TEXT",
    "تكينتيردند_2_CF_ونيكوديتيكست": "tkinterdnd2.CF_UNICODETEXT",
    "تكينتيردند_2_COPY": "tkinterdnd2.COPY",
    "تكينتيردند_2_DND_ALL": "tkinterdnd2.DND_ALL",
    "تكينتيردند_2_DND_FILES": "tkinterdnd2.DND_FILES",
    "تكينتيردند_2_DND_TEXT": "tkinterdnd2.DND_TEXT",
    "تكينتيردند_2_LINK": "tkinterdnd2.LINK",
    "تكينتيردند_2_MOVE": "tkinterdnd2.MOVE",
    "تكينتيردند_2_NONE": "tkinterdnd2.NONE",
    "تكينتيردند_2_بريفات": "tkinterdnd2.PRIVATE",
    "تكينتيردند_2_ريفوس_DROP": "tkinterdnd2.REFUSE_DROP",
}

IMPORT_MODULES = ['tkinterdnd2', 'tkinterdnd2.TkinterDnD']
IMPORT_CHECK = r"(?<![\w.])(?:tkinterdnd2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TKINTERDND2_HELP = [
    "# tkinterdnd2 - مكتبة tkinterdnd2 للغة APL",
]

_TKINTERDND2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tkinterdnd2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TKINTERDND2_CONSTS:
        return TKINTERDND2_CONSTS[word]
    if word in TKINTERDND2_FUNCS:
        return TKINTERDND2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TKINTERDND2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TKINTERDND2_TOKEN.sub(_tkinterdnd2_replace, text)
