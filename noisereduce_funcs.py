"""مولّد تلقائياً — مكتبة noisereduce لـ APL.

مكتبة noisereduce للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية noisereduce، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NOISEREDUCE_FUNCS = {
    "نويسيريدوك_بلوتينج_بلوت_إحصاءات_اند_صفّي": "noisereduce.plotting.plot_statistics_and_filter",
    "نويسيريدوك_بلوتينج_بلوت_ريدوكتيون_ستيبس": "noisereduce.plotting.plot_reduction_steps",
    "نويسيريدوك_بلوتينج_بلوت_سبيكتروجرام": "noisereduce.plotting.plot_spectrogram",
    "نويسيريدوك_تورتشجات_تورتشجات_تورتش_جات": "noisereduce.torchgate.torchgate.TorchGate",
    "نويسيريدوك_تورتشجات_تورتشجات_تورتش_جات_فوروارد": "noisereduce.torchgate.torchgate.TorchGate.forward",
    "نويسيريدوك_تورتشجات_وتيلس_امب_إلى_دب": "noisereduce.torchgate.utils.amp_to_db",
    "نويسيريدوك_تورتشجات_وتيلس_تيمبيراتور_سيجمويد": "noisereduce.torchgate.utils.temperature_sigmoid",
    "نويسيريدوك_تورتشجات_وتيلس_لينسباك": "noisereduce.torchgate.utils.linspace",
    "نويسيريدوك_جينيرات_نويس_باند_ليميتيد_نويس": "noisereduce.generate_noise.band_limited_noise",
    "نويسيريدوك_جينيرات_نويس_فتنويس": "noisereduce.generate_noise.fftnoise",
    "نويسيريدوك_سبيكترالجات_أساس_سبيكترال_جات": "noisereduce.spectralgate.base.SpectralGate",
    "نويسيريدوك_سبيكترالجات_أساس_سبيكترال_جات_جلب_تراسيس": "noisereduce.spectralgate.base.SpectralGate.get_traces",
    "نويسيريدوك_سبيكترالجات_أساس_سبيكترال_جات_صفّي_مقطع": "noisereduce.spectralgate.base.SpectralGate.filter_chunk",
    "نويسيريدوك_سبيكترالجات_ستاتيوناري_سبيكترال_جات_ستاتيوناري": "noisereduce.spectralgate.stationary.SpectralGateStationary",
    "نويسيريدوك_سبيكترالجات_ستاتيوناري_سبيكترال_جات_ستاتيوناري_سبيكترال_جاتينج_ستاتيوناري": "noisereduce.spectralgate.stationary.SpectralGateStationary.spectral_gating_stationary",
    "نويسيريدوك_سبيكترالجات_ستريميد_تورتش_جات_ستريميد_تورتش_جات": "noisereduce.spectralgate.streamed_torch_gate.StreamedTorchGate",
    "نويسيريدوك_سبيكترالجات_نونستاتيوناري_جلب_وقت_سموثيد_ريبريسينتاتيون": "noisereduce.spectralgate.nonstationary.get_time_smoothed_representation",
    "نويسيريدوك_سبيكترالجات_نونستاتيوناري_سبيكترال_جات_نون_ستاتيوناري": "noisereduce.spectralgate.nonstationary.SpectralGateNonStationary",
    "نويسيريدوك_سبيكترالجات_نونستاتيوناري_سبيكترال_جات_نون_ستاتيوناري_سبيكترال_جاتينج_نونستاتيوناري": "noisereduce.spectralgate.nonstationary.SpectralGateNonStationary.spectral_gating_nonstationary",
    "نويسيريدوك_سبيكترالجات_وتيلس_سيجمويد": "noisereduce.spectralgate.utils.sigmoid",
    "نويسيريدوك_نويسيريدوك_ريدوك_نويس": "noisereduce.noisereduce.reduce_noise",
    "نويسيريدوك_وتيلس_صحيح_16_إلى_عشري_32": "noisereduce.utils.int16_to_float32",
    "نويسيريدوك_وتيلس_عشري_32_إلى_صحيح_16": "noisereduce.utils.float32_to_int16",
}

NOISEREDUCE_CONSTS = {
    "نويسيريدوك_سبيكترالجات_TORCH_افيلابل": "noisereduce.spectralgate.TORCH_AVAILABLE",
    "نويسيريدوك_نويسيريدوك_TORCH_افيلابل": "noisereduce.noisereduce.TORCH_AVAILABLE",
}

IMPORT_MODULES = ['noisereduce', 'noisereduce.generate_noise', 'noisereduce.noisereduce', 'noisereduce.plotting', 'noisereduce.spectralgate', 'noisereduce.spectralgate.base', 'noisereduce.spectralgate.nonstationary', 'noisereduce.spectralgate.stationary', 'noisereduce.spectralgate.streamed_torch_gate', 'noisereduce.spectralgate.utils', 'noisereduce.torchgate.torchgate', 'noisereduce.torchgate.utils', 'noisereduce.utils']
IMPORT_CHECK = r"(?<![\w.])(?:noisereduce)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NOISEREDUCE_HELP = [
    "# noisereduce - مكتبة noisereduce للغة APL",
]

_NOISEREDUCE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _noisereduce_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NOISEREDUCE_CONSTS:
        return NOISEREDUCE_CONSTS[word]
    if word in NOISEREDUCE_FUNCS:
        return NOISEREDUCE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NOISEREDUCE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NOISEREDUCE_TOKEN.sub(_noisereduce_replace, text)
