"""مولّد تلقائياً — مكتبة import_ipynb لـ APL.

مكتبة import_ipynb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية import_ipynb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IMPORT_IPYNB_FUNCS = {
    "يمبورت_يبينب_جد_نوتيبوك": "import_ipynb.find_notebook",
    "يمبورت_يبينب_نوتيبوك_فيندير": "import_ipynb.NotebookFinder",
    "يمبورت_يبينب_نوتيبوك_فيندير_جد_سبيك": "import_ipynb.NotebookFinder.find_spec",
    "يمبورت_يبينب_نوتيبوك_لودير": "import_ipynb.NotebookLoader",
    "يمبورت_يبينب_نوتيبوك_لودير_إنشاء_مودول": "import_ipynb.NotebookLoader.create_module",
    "يمبورت_يبينب_نوتيبوك_لودير_يكسيك_مودول": "import_ipynb.NotebookLoader.exec_module",
}

IMPORT_IPYNB_CONSTS = {
}

IMPORT_MODULES = ['import_ipynb']
IMPORT_CHECK = r"(?<![\w.])(?:import_ipynb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IMPORT_IPYNB_HELP = [
    "# import_ipynb - مكتبة import_ipynb للغة APL",
]

_IMPORT_IPYNB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _import_ipynb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IMPORT_IPYNB_CONSTS:
        return IMPORT_IPYNB_CONSTS[word]
    if word in IMPORT_IPYNB_FUNCS:
        return IMPORT_IPYNB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IMPORT_IPYNB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IMPORT_IPYNB_TOKEN.sub(_import_ipynb_replace, text)
