"""مولّد تلقائياً — مكتبة thop لـ APL.

مكتبة thop للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية thop، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

THOP_FUNCS = {
    "ثوب_رن_هوكس_عدد_جرو": "thop.rnn_hooks.count_gru",
    "ثوب_رن_هوكس_عدد_جرو_سيل": "thop.rnn_hooks.count_gru_cell",
    "ثوب_رن_هوكس_عدد_رن": "thop.rnn_hooks.count_rnn",
    "ثوب_رن_هوكس_عدد_رن_سيل": "thop.rnn_hooks.count_rnn_cell",
    "ثوب_رن_هوكس_عدد_لستم": "thop.rnn_hooks.count_lstm",
    "ثوب_رن_هوكس_عدد_لستم_سيل": "thop.rnn_hooks.count_lstm_cell",
    "ثوب_فكس_بروفيل_عدد_زيرو_وبس": "thop.fx_profile.count_zero_ops",
    "ثوب_فكس_بروفيل_عدد_ضرب_مصفوفات": "thop.fx_profile.count_matmul",
    "ثوب_فكس_بروفيل_عدد_فن_كونف_2_د": "thop.fx_profile.count_fn_conv2d",
    "ثوب_فكس_بروفيل_عدد_فن_لينير": "thop.fx_profile.count_fn_linear",
    "ثوب_فكس_بروفيل_عدد_قيّد": "thop.fx_profile.count_clamp",
    "ثوب_فكس_بروفيل_عدد_مول": "thop.fx_profile.count_mul",
    "ثوب_فكس_بروفيل_عدد_ن_بن_2_د": "thop.fx_profile.count_nn_bn2d",
    "ثوب_فكس_بروفيل_عدد_ن_كونف_2_د": "thop.fx_profile.count_nn_conv2d",
    "ثوب_فكس_بروفيل_عدد_ن_لينير": "thop.fx_profile.count_nn_linear",
    "ثوب_فكس_بروفيل_فكس_بروفيل": "thop.fx_profile.fx_profile",
    "ثوب_فكس_بروفيل_نول_برينت": "thop.fx_profile.null_print",
    "ثوب_فيسيون_باسيك_هوكس_زيرو_وبس": "thop.vision.basic_hooks.zero_ops",
    "ثوب_فيسيون_باسيك_هوكس_عدد_اداب_افجبول": "thop.vision.basic_hooks.count_adap_avgpool",
    "ثوب_فيسيون_باسيك_هوكس_عدد_افجبول": "thop.vision.basic_hooks.count_avgpool",
    "ثوب_فيسيون_باسيك_هوكس_عدد_باراميتيرس": "thop.vision.basic_hooks.count_parameters",
    "ثوب_فيسيون_باسيك_هوكس_عدد_بريلو": "thop.vision.basic_hooks.count_prelu",
    "ثوب_فيسيون_باسيك_هوكس_عدد_ريلو": "thop.vision.basic_hooks.count_relu",
    "ثوب_فيسيون_باسيك_هوكس_عدد_سوفتماكس": "thop.vision.basic_hooks.count_softmax",
    "ثوب_فيسيون_باسيك_هوكس_عدد_كونف_ند": "thop.vision.basic_hooks.count_convNd",
    "ثوب_فيسيون_باسيك_هوكس_عدد_كونف_ند_فير_2": "thop.vision.basic_hooks.count_convNd_ver2",
    "ثوب_فيسيون_باسيك_هوكس_عدد_لينير": "thop.vision.basic_hooks.count_linear",
    "ثوب_فيسيون_باسيك_هوكس_عدد_نورماليزاتيون": "thop.vision.basic_hooks.count_normalization",
    "ثوب_فيسيون_باسيك_هوكس_عدد_وبسامبل": "thop.vision.basic_hooks.count_upsample",
    "ثوب_فيسيون_كالك_فونك_كالكولات_ادابتيف_افج": "thop.vision.calc_func.calculate_adaptive_avg",
    "ثوب_فيسيون_كالك_فونك_كالكولات_افجبول": "thop.vision.calc_func.calculate_avgpool",
    "ثوب_فيسيون_كالك_فونك_كالكولات_باراميتيرس": "thop.vision.calc_func.calculate_parameters",
    "ثوب_فيسيون_كالك_فونك_كالكولات_ريلو": "thop.vision.calc_func.calculate_relu",
    "ثوب_فيسيون_كالك_فونك_كالكولات_ريلو_فلوبس": "thop.vision.calc_func.calculate_relu_flops",
    "ثوب_فيسيون_كالك_فونك_كالكولات_زيرو_وبس": "thop.vision.calc_func.calculate_zero_ops",
    "ثوب_فيسيون_كالك_فونك_كالكولات_سوفتماكس": "thop.vision.calc_func.calculate_softmax",
    "ثوب_فيسيون_كالك_فونك_كالكولات_كونف": "thop.vision.calc_func.calculate_conv",
    "ثوب_فيسيون_كالك_فونك_كالكولات_كونف_2_د_فلوبس": "thop.vision.calc_func.calculate_conv2d_flops",
    "ثوب_فيسيون_كالك_فونك_كالكولات_لينير": "thop.vision.calc_func.calculate_linear",
    "ثوب_فيسيون_كالك_فونك_كالكولات_نورم": "thop.vision.calc_func.calculate_norm",
    "ثوب_فيسيون_كالك_فونك_كالكولات_وبسامبل": "thop.vision.calc_func.calculate_upsample",
    "ثوب_فيسيون_كالك_فونك_كاونتير_بو": "thop.vision.calc_func.counter_pow",
    "ثوب_فيسيون_كالك_فونك_كاونتير_ديف": "thop.vision.calc_func.counter_div",
    "ثوب_فيسيون_كالك_فونك_كاونتير_سقرت": "thop.vision.calc_func.counter_sqrt",
    "ثوب_فيسيون_كالك_فونك_كاونتير_ضرب_مصفوفات": "thop.vision.calc_func.counter_matmul",
    "ثوب_فيسيون_كالك_فونك_كاونتير_مول": "thop.vision.calc_func.counter_mul",
    "ثوب_فيسيون_كالك_فونك_ل_برود": "thop.vision.calc_func.l_prod",
    "ثوب_فيسيون_كالك_فونك_ل_مجموع": "thop.vision.calc_func.l_sum",
    "ثوب_وتيلس_كليفير_فورمات": "thop.utils.clever_format",
    "ثوب_وتيلس_كولورفول_برينت": "thop.utils.colorful_print",
}

THOP_CONSTS = {
    "ثوب_وتيلس_COLOR_GREEN": "thop.utils.COLOR_GREEN",
    "ثوب_وتيلس_COLOR_RED": "thop.utils.COLOR_RED",
    "ثوب_وتيلس_COLOR_يلو": "thop.utils.COLOR_YELLOW",
}

IMPORT_MODULES = ['thop', 'thop.fx_profile', 'thop.profile', 'thop.rnn_hooks', 'thop.utils', 'thop.vision.basic_hooks', 'thop.vision.calc_func']
IMPORT_CHECK = r"(?<![\w.])(?:thop)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

THOP_HELP = [
    "# thop - مكتبة thop للغة APL",
]

_THOP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _thop_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in THOP_CONSTS:
        return THOP_CONSTS[word]
    if word in THOP_FUNCS:
        return THOP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def THOP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _THOP_TOKEN.sub(_thop_replace, text)
