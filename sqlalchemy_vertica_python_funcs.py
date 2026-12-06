"""مولّد تلقائياً — مكتبة sqlalchemy_vertica_python لـ APL.

مكتبة sqla_vertica_python للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sqla_vertica_python، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SQLALCHEMY_VERTICA_PYTHON_FUNCS = {
    "سقلا_فيرتيكا_بيثون_فيرتيكا_بيثون_فيرتيكا_دياليكت": "sqla_vertica_python.vertica_python.VerticaDialect",
    "سقلا_فيرتيكا_بيثون_فيرتيكا_بيثون_فيرتيكا_دياليكت_إنشاء_كونيكت_ارجس": "sqla_vertica_python.vertica_python.VerticaDialect.create_connect_args",
    "سقلا_فيرتيكا_بيثون_فيرتيكا_بيثون_فيرتيكا_دياليكت_جلب_بك_كونسترينت": "sqla_vertica_python.vertica_python.VerticaDialect.get_pk_constraint",
    "سقلا_فيرتيكا_بيثون_فيرتيكا_بيثون_فيرتيكا_دياليكت_جلب_تابل_كومينت": "sqla_vertica_python.vertica_python.VerticaDialect.get_table_comment",
    "سقلا_فيرتيكا_بيثون_فيرتيكا_بيثون_فيرتيكا_دياليكت_جلب_تابل_ناميس": "sqla_vertica_python.vertica_python.VerticaDialect.get_table_names",
    "سقلا_فيرتيكا_بيثون_فيرتيكا_بيثون_فيرتيكا_دياليكت_جلب_تشيك_كونسترينتس": "sqla_vertica_python.vertica_python.VerticaDialect.get_check_constraints",
    "سقلا_فيرتيكا_بيثون_فيرتيكا_بيثون_فيرتيكا_دياليكت_جلب_ستشيما_ناميس": "sqla_vertica_python.vertica_python.VerticaDialect.get_schema_names",
    "سقلا_فيرتيكا_بيثون_فيرتيكا_بيثون_فيرتيكا_دياليكت_جلب_عرض_ناميس": "sqla_vertica_python.vertica_python.VerticaDialect.get_view_names",
    "سقلا_فيرتيكا_بيثون_فيرتيكا_بيثون_فيرتيكا_دياليكت_جلب_فريد_كونسترينتس": "sqla_vertica_python.vertica_python.VerticaDialect.get_unique_constraints",
    "سقلا_فيرتيكا_بيثون_فيرتيكا_بيثون_فيرتيكا_دياليكت_جلب_فوريجن_مفاتيح": "sqla_vertica_python.vertica_python.VerticaDialect.get_foreign_keys",
    "سقلا_فيرتيكا_بيثون_فيرتيكا_بيثون_فيرتيكا_دياليكت_جلب_كولومنس": "sqla_vertica_python.vertica_python.VerticaDialect.get_columns",
    "سقلا_فيرتيكا_بيثون_فيرتيكا_بيثون_فيرتيكا_دياليكت_جلب_ينديكسيس": "sqla_vertica_python.vertica_python.VerticaDialect.get_indexes",
    "سقلا_فيرتيكا_بيثون_فيرتيكا_بيثون_فيرتيكا_دياليكت_دبابي": "sqla_vertica_python.vertica_python.VerticaDialect.dbapi",
    "سقلا_فيرتيكا_بيثون_فيرتيكا_بيثون_فيرتيكا_دياليكت_فيسيت_إنشاء_فهرس": "sqla_vertica_python.vertica_python.VerticaDialect.visit_create_index",
    "سقلا_فيرتيكا_بيثون_فيرتيكا_بيثون_فيرتيكا_دياليكت_هل_ديسكونيكت": "sqla_vertica_python.vertica_python.VerticaDialect.is_disconnect",
    "سقلا_فيرتيكا_بيثون_فيرتيكا_بيثون_فيرتيكا_دياليكت_يمبورت_دبابي": "sqla_vertica_python.vertica_python.VerticaDialect.import_dbapi",
    "سقلا_فيرتيكا_بيثون_فيرتيكا_بيثون_فيرتيكا_دياليكت_يملك_تابل": "sqla_vertica_python.vertica_python.VerticaDialect.has_table",
    "سقلا_فيرتيكا_بيثون_فيرتيكا_بيثون_فيرتيكا_دياليكت_يملك_تسلسل": "sqla_vertica_python.vertica_python.VerticaDialect.has_sequence",
    "سقلا_فيرتيكا_بيثون_فيرتيكا_بيثون_فيرتيكا_دياليكت_يملك_ستشيما": "sqla_vertica_python.vertica_python.VerticaDialect.has_schema",
    "سقلا_فيرتيكا_بيثون_فيرتيكا_بيثون_فيرتيكا_دياليكت_يملك_نوع": "sqla_vertica_python.vertica_python.VerticaDialect.has_type",
    "سقلا_فيرتيكا_بيثون_فيرتيكا_بيثون_فيرتيكا_دياليكت_ينيتياليز": "sqla_vertica_python.vertica_python.VerticaDialect.initialize",
    "سقلا_فيرتيكا_بيثون_فيرتيكا_بيثون_وس_يدينتيتي": "sqla_vertica_python.vertica_python.use_identity",
}

SQLALCHEMY_VERTICA_PYTHON_CONSTS = {
}

IMPORT_MODULES = ['sqla_vertica_python', 'sqla_vertica_python.vertica_python']
IMPORT_CHECK = r"(?<![\w.])(?:sqla_vertica_python)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SQLALCHEMY_VERTICA_PYTHON_HELP = [
    "# sqlalchemy_vertica_python - مكتبة sqla_vertica_python للغة APL",
]

_SQLALCHEMY_VERTICA_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sqlalchemy_vertica_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SQLALCHEMY_VERTICA_PYTHON_CONSTS:
        return SQLALCHEMY_VERTICA_PYTHON_CONSTS[word]
    if word in SQLALCHEMY_VERTICA_PYTHON_FUNCS:
        return SQLALCHEMY_VERTICA_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SQLALCHEMY_VERTICA_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SQLALCHEMY_VERTICA_PYTHON_TOKEN.sub(_sqlalchemy_vertica_python_replace, text)
