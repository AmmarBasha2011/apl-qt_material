"""مولّد تلقائياً — مكتبة qt_material لـ APL.

مكتبة qt_material للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية qt_material، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QT_MATERIAL_FUNCS = {
    "قت_ماتيريال_أضف_فونتس": "qt_material.add_fonts",
    "قت_ماتيريال_ابلي_ستيليشيت": "qt_material.apply_stylesheet",
    "قت_ماتيريال_بويلد_ستيليشيت": "qt_material.build_stylesheet",
    "قت_ماتيريال_جلب_ثيم": "qt_material.get_theme",
    "قت_ماتيريال_جلب_هوك_ديرس": "qt_material.get_hook_dirs",
    "قت_ماتيريال_دينسيتي": "qt_material.density",
    "قت_ماتيريال_ريساورسيس_جينيرات_ريساورس_جينيراتور": "qt_material.resources.generate.ResourseGenerator",
    "قت_ماتيريال_ريساورسيس_جينيرات_ريساورس_جينيراتور_جينيرات": "qt_material.resources.generate.ResourseGenerator.generate",
    "قت_ماتيريال_ريساورسيس_جينيرات_ريساورس_جينيراتور_ريبلاك_كولور": "qt_material.resources.generate.ResourseGenerator.replace_color",
    "قت_ماتيريال_ضبط_يكونس_ثيم": "qt_material.set_icons_theme",
    "قت_ماتيريال_قائمة_ثيميس": "qt_material.list_themes",
    "قت_ماتيريال_قت_ستيل_تولس": "qt_material.QtStyleTools",
    "قت_ماتيريال_قت_ستيل_تولس_أضف_مينو_ثيم": "qt_material.QtStyleTools.add_menu_theme",
    "قت_ماتيريال_قت_ستيل_تولس_أضف_مينو_دينسيتي": "qt_material.QtStyleTools.add_menu_density",
    "قت_ماتيريال_قت_ستيل_تولس_ابلي_ستيليشيت": "qt_material.QtStyleTools.apply_stylesheet",
    "قت_ماتيريال_قت_ستيل_تولس_جلب_كولور": "qt_material.QtStyleTools.get_color",
    "قت_ماتيريال_قت_ستيل_تولس_حدّث_بوتونس": "qt_material.QtStyleTools.update_buttons",
    "قت_ماتيريال_قت_ستيل_تولس_حدّث_ثيم": "qt_material.QtStyleTools.update_theme",
    "قت_ماتيريال_قت_ستيل_تولس_حدّث_ثيم_يفينت": "qt_material.QtStyleTools.update_theme_event",
    "قت_ماتيريال_قت_ستيل_تولس_ريجيستير_مدي_اريس": "qt_material.QtStyleTools.register_mdi_areas",
    "قت_ماتيريال_قت_ستيل_تولس_شو_دوك_ثيم": "qt_material.QtStyleTools.show_dock_theme",
    "قت_ماتيريال_قت_ستيل_تولس_ضبط_كولور": "qt_material.QtStyleTools.set_color",
    "قت_ماتيريال_قت_ستيل_تولس_ضبط_يكسترا": "qt_material.QtStyleTools.set_extra",
    "قت_ماتيريال_قت_ستيل_تولس_ضبط_يكسترا_كولورس": "qt_material.QtStyleTools.set_extra_colors",
    "قت_ماتيريال_وباسيتي": "qt_material.opacity",
    "قت_ماتيريال_يكسبورت_ثيم": "qt_material.export_theme",
}

QT_MATERIAL_CONSTS = {
    "قت_ماتيريال_GUI": "qt_material.GUI",
    "قت_ماتيريال_تيمبلات_FILE": "qt_material.TEMPLATE_FILE",
    "قت_ماتيريال_ريساورسيس_PATH": "qt_material.RESOURCES_PATH",
    "قت_ماتيريال_ريساورسيس_جينيرات_ريساورسيس_PATH": "qt_material.resources.generate.RESOURCES_PATH",
    "قت_ماتيريال_ريساورسيس_ريساورسيس_PATH": "qt_material.resources.RESOURCES_PATH",
}

IMPORT_MODULES = ['qt_material', 'qt_material.resources', 'qt_material.resources.generate']
IMPORT_CHECK = r"(?<![\w.])(?:qt_material)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QT_MATERIAL_HELP = [
    "# qt_material - مكتبة qt_material للغة APL",
]

_QT_MATERIAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _qt_material_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QT_MATERIAL_CONSTS:
        return QT_MATERIAL_CONSTS[word]
    if word in QT_MATERIAL_FUNCS:
        return QT_MATERIAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QT_MATERIAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QT_MATERIAL_TOKEN.sub(_qt_material_replace, text)
