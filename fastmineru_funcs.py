"""مولّد تلقائياً — مكتبة fastmineru لـ APL.

مكتبة fastmineru للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastmineru، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTMINERU_FUNCS = {
    "فاستمينيرو_كلي_إعداد_ماناجير_أضف_يكسامبل_سيرفيسيس": "fastmineru.cli.config_manager.add_example_services",
    "فاستمينيرو_كلي_إعداد_ماناجير_إعداد_كونستانتس": "fastmineru.cli.config_manager.ConfigConstants",
    "فاستمينيرو_كلي_إعداد_ماناجير_جلب_افتراضي_إعداد": "fastmineru.cli.config_manager.get_default_config",
    "فاستمينيرو_كلي_إعداد_ماناجير_جلب_افتراضي_إعداد_مسار": "fastmineru.cli.config_manager.get_default_config_path",
    "فاستمينيرو_كلي_إعداد_ماناجير_جلب_يكسامبل_سيرفيسيس": "fastmineru.cli.config_manager.get_example_services",
    "فاستمينيرو_كلي_إعداد_ماناجير_حمّل_إعداد": "fastmineru.cli.config_manager.load_config",
    "فاستمينيرو_كلي_إعداد_ماناجير_ساف_إعداد": "fastmineru.cli.config_manager.save_config",
    "فاستمينيرو_كلي_إعداد_ماناجير_شو_إعداد": "fastmineru.cli.config_manager.show_config",
    "فاستمينيرو_كلي_إعداد_ماناجير_فاليدات_إعداد": "fastmineru.cli.config_manager.validate_config",
    "فاستمينيرو_كلي_إعداد_ماناجير_هاندل_إعداد": "fastmineru.cli.config_manager.handle_config",
    "فاستمينيرو_كلي_إعداد_ماناجير_ينيت_إعداد": "fastmineru.cli.config_manager.init_config",
    "فاستمينيرو_هيلو_مين": "fastmineru.hello.main",
    "فاستمينيرو_هيلو_هيلو_ورلد": "fastmineru.hello.hello_world",
}

FASTMINERU_CONSTS = {
    "فاستمينيرو_كلي_إعداد_ماناجير_إعداد_كونستانتس_APP_NAME": "fastmineru.cli.config_manager.ConfigConstants.APP_NAME",
    "فاستمينيرو_كلي_إعداد_ماناجير_إعداد_كونستانتس_إعداد_فيلينام": "fastmineru.cli.config_manager.ConfigConstants.CONFIG_FILENAME",
    "فاستمينيرو_كلي_إعداد_ماناجير_إعداد_كونستانتس_افتراضي_فيرسيون": "fastmineru.cli.config_manager.ConfigConstants.DEFAULT_VERSION",
    "فاستمينيرو_كلي_إعداد_ماناجير_إعداد_كونستانتس_سيباراتور_CHAR": "fastmineru.cli.config_manager.ConfigConstants.SEPARATOR_CHAR",
    "فاستمينيرو_كلي_إعداد_ماناجير_إعداد_كونستانتس_سيباراتور_طول": "fastmineru.cli.config_manager.ConfigConstants.SEPARATOR_LENGTH",
}

IMPORT_MODULES = ['fastmineru', 'fastmineru.cli.config_manager', 'fastmineru.cli.main', 'fastmineru.hello']
IMPORT_CHECK = r"(?<![\w.])(?:fastmineru)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTMINERU_HELP = [
    "# fastmineru - مكتبة fastmineru للغة APL",
]

_FASTMINERU_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastmineru_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTMINERU_CONSTS:
        return FASTMINERU_CONSTS[word]
    if word in FASTMINERU_FUNCS:
        return FASTMINERU_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTMINERU_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTMINERU_TOKEN.sub(_fastmineru_replace, text)
