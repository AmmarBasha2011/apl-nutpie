"""مولّد تلقائياً — مكتبة nutpie لـ APL.

مكتبة nutpie للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nutpie، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NUTPIE_FUNCS = {
    "نوتبي_كومبيل_بيمك_ادريس_اس_فويد_بوينتير": "nutpie.compile_pymc.address_as_void_pointer",
    "نوتبي_كومبيل_بيمك_حدّث_وسير_بيانات": "nutpie.compile_pymc.update_user_data",
    "نوتبي_كومبيل_بيمك_كومبيل_بيمك_موديل": "nutpie.compile_pymc.compile_pymc_model",
    "نوتبي_كومبيل_بيمك_كومبيليد_بي_MC_موديل": "nutpie.compile_pymc.CompiledPyMCModel",
    "نوتبي_كومبيل_بيمك_كومبيليد_بي_MC_موديل_ويث_بيانات": "nutpie.compile_pymc.CompiledPyMCModel.with_data",
    "نوتبي_كومبيل_بيمك_كومبيليد_بي_MC_موديل_ويث_ترانسفورم_ادابت": "nutpie.compile_pymc.CompiledPyMCModel.with_transform_adapt",
    "نوتبي_كومبيل_بيمك_ماك_وسير_بيانات": "nutpie.compile_pymc.make_user_data",
    "نوتبي_كومبيل_بيمك_ماك_يكستراكتيون_فن": "nutpie.compile_pymc.make_extraction_fn",
    "نوتبي_كومبيل_بيمك_ينترينسيك": "nutpie.compile_pymc.intrinsic",
    "نوتبي_كومبيل_ستان_كومبيل_ستان_موديل": "nutpie.compile_stan.compile_stan_model",
    "نوتبي_كومبيل_ستان_كومبيليد_ستان_موديل": "nutpie.compile_stan.CompiledStanModel",
    "نوتبي_كومبيل_ستان_كومبيليد_ستان_موديل_ويث_بيانات": "nutpie.compile_stan.CompiledStanModel.with_data",
    "نوتبي_كومبيل_ستان_كومبيليد_ستان_موديل_ويث_ترانسفورم_ادابت": "nutpie.compile_stan.CompiledStanModel.with_transform_adapt",
    "نوتبي_كومبيل_ستان_كومبيليد_ستان_موديل_ويث_ديمس": "nutpie.compile_stan.CompiledStanModel.with_dims",
    "نوتبي_كومبيل_ستان_كومبيليد_ستان_موديل_ويث_كوردس": "nutpie.compile_stan.CompiledStanModel.with_coords",
    "نوتبي_كومبيليد_بيفونك_بي_فونك_موديل": "nutpie.compiled_pyfunc.PyFuncModel",
    "نوتبي_كومبيليد_بيفونك_بي_فونك_موديل_ويث_بيانات": "nutpie.compiled_pyfunc.PyFuncModel.with_data",
    "نوتبي_كومبيليد_بيفونك_بي_فونك_موديل_ويث_ترانسفورم_ادابت": "nutpie.compiled_pyfunc.PyFuncModel.with_transform_adapt",
    "نوتبي_كومبيليد_بيفونك_فروم_بيفونك": "nutpie.compiled_pyfunc.from_pyfunc",
}

NUTPIE_CONSTS = {
    "نوتبي_كومبيل_بيمك_TYPE_تشيكينج": "nutpie.compile_pymc.TYPE_CHECKING",
}

IMPORT_MODULES = ['nutpie', 'nutpie.compile_pymc', 'nutpie.compile_stan', 'nutpie.compiled_pyfunc', 'nutpie.sample']
IMPORT_CHECK = r"(?<![\w.])(?:nutpie)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NUTPIE_HELP = [
    "# nutpie - مكتبة nutpie للغة APL",
]

_NUTPIE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nutpie_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NUTPIE_CONSTS:
        return NUTPIE_CONSTS[word]
    if word in NUTPIE_FUNCS:
        return NUTPIE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NUTPIE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NUTPIE_TOKEN.sub(_nutpie_replace, text)
