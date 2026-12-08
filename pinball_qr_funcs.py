"""مولّد تلقائياً — مكتبة pinball_qr لـ APL.

مكتبة pinball للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pinball، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PINBALL_QR_FUNCS = {
    "بينبال_لينير_سولفيرس_أساس_أساس_سولفير": "pinball.linear.solvers.base.BaseSolver",
    "بينبال_لينير_سولفيرس_أساس_أساس_سولفير_سوبورتس_مولتيبل_كوانتيليس": "pinball.linear.solvers.base.BaseSolver.supports_multiple_quantiles",
    "بينبال_لينير_سولفيرس_أساس_أساس_سولفير_سولف": "pinball.linear.solvers.base.BaseSolver.solve",
    "بينبال_لينير_سولفيرس_أساس_أساس_سولفير_فاليدات_ينبوتس": "pinball.linear.solvers.base.BaseSolver.validate_inputs",
    "بينبال_لينير_سولفيرس_أساس_سولفير_نتيجة": "pinball.linear.solvers.base.SolverResult",
    "بينبال_لينير_سولفيرس_بر_BR_سولفير": "pinball.linear.solvers.br.BRSolver",
    "بينبال_لينير_سولفيرس_بر_BR_سولفير_سوبورتس_مولتيبل_كوانتيليس": "pinball.linear.solvers.br.BRSolver.supports_multiple_quantiles",
    "بينبال_لينير_سولفيرس_بر_BR_سولفير_فاليدات_ينبوتس": "pinball.linear.solvers.br.BRSolver.validate_inputs",
    "بينبال_لينير_سولفيرس_بفن_بريبروسيسينج_سولفير": "pinball.linear.solvers.pfn.PreprocessingSolver",
    "بينبال_لينير_سولفيرس_بوجس_POGS_سولفير": "pinball.linear.solvers.pogs.POGSSolver",
    "بينبال_لينير_سولفيرس_جلب_سولفير": "pinball.linear.solvers.get_solver",
    "بينبال_لينير_سولفيرس_ريجيستير_سولفير": "pinball.linear.solvers.register_solver",
    "بينبال_لينير_سولفيرس_فنب_FNB_سولفير": "pinball.linear.solvers.fnb.FNBSolver",
    "بينبال_لينير_سولفيرس_فنب_FNB_سولفير_فاليدات_ينبوتس": "pinball.linear.solvers.fnb.FNBSolver.validate_inputs",
    "بينبال_لينير_سولفيرس_قائمة_سولفيرس": "pinball.linear.solvers.list_solvers",
    "بينبال_لينير_سولفيرس_لاسو_لاسو_سولفير": "pinball.linear.solvers.lasso.LassoSolver",
    "بينبال_وتيل_باندويدث_بوفينجير": "pinball.util.bandwidth.bofinger",
    "بينبال_وتيل_باندويدث_تشامبيرلين": "pinball.util.bandwidth.chamberlain",
    "بينبال_وتيل_باندويدث_هال_شيثير": "pinball.util.bandwidth.hall_sheather",
    "بينبال_وتيل_لامبدا_سيليكتيون_لامبدا_هات_بكف": "pinball.util.lambda_selection.lambda_hat_bcv",
}

PINBALL_QR_CONSTS = {
}

IMPORT_MODULES = ['pinball', 'pinball.linear.solvers', 'pinball.linear.solvers.base', 'pinball.linear.solvers.br', 'pinball.linear.solvers.fnb', 'pinball.linear.solvers.lasso', 'pinball.linear.solvers.pfn', 'pinball.linear.solvers.pogs', 'pinball.util.bandwidth', 'pinball.util.lambda_selection']
IMPORT_CHECK = r"(?<![\w.])(?:pinball)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PINBALL_QR_HELP = [
    "# pinball_qr - مكتبة pinball للغة APL",
]

_PINBALL_QR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pinball_qr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PINBALL_QR_CONSTS:
        return PINBALL_QR_CONSTS[word]
    if word in PINBALL_QR_FUNCS:
        return PINBALL_QR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PINBALL_QR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PINBALL_QR_TOKEN.sub(_pinball_qr_replace, text)
