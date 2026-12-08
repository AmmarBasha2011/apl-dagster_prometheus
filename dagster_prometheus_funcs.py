"""مولّد تلقائياً — مكتبة dagster_prometheus لـ APL.

مكتبة dagster_prometheus للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dagster_prometheus، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DAGSTER_PROMETHEUS_FUNCS = {
    "داجستير_بروميثيوس_ريساورسيس_بروميثيوس_ريساورك": "dagster_prometheus.resources.PrometheusResource",
    "داجستير_بروميثيوس_ريساورسيس_بروميثيوس_ريساورك_احذف_فروم_جاتيوي": "dagster_prometheus.resources.PrometheusResource.delete_from_gateway",
    "داجستير_بروميثيوس_ريساورسيس_بروميثيوس_ريساورك_بوش_إلى_جاتيوي": "dagster_prometheus.resources.PrometheusResource.push_to_gateway",
    "داجستير_بروميثيوس_ريساورسيس_بروميثيوس_ريساورك_بوشاد_إلى_جاتيوي": "dagster_prometheus.resources.PrometheusResource.pushadd_to_gateway",
    "داجستير_بروميثيوس_ريساورسيس_بروميثيوس_ريساورك_سيتوب_فور_يكسيكوتيون": "dagster_prometheus.resources.PrometheusResource.setup_for_execution",
    "داجستير_بروميثيوس_ريساورسيس_بروميثيوس_ريساورك_موديل_بوست_ينيت": "dagster_prometheus.resources.PrometheusResource.model_post_init",
    "داجستير_بروميثيوس_ريساورسيس_بروميثيوس_كلينت": "dagster_prometheus.resources.PrometheusClient",
}

DAGSTER_PROMETHEUS_CONSTS = {
}

IMPORT_MODULES = ['dagster_prometheus', 'dagster_prometheus.resources']
IMPORT_CHECK = r"(?<![\w.])(?:dagster_prometheus)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DAGSTER_PROMETHEUS_HELP = [
    "# dagster_prometheus - مكتبة dagster_prometheus للغة APL",
]

_DAGSTER_PROMETHEUS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dagster_prometheus_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DAGSTER_PROMETHEUS_CONSTS:
        return DAGSTER_PROMETHEUS_CONSTS[word]
    if word in DAGSTER_PROMETHEUS_FUNCS:
        return DAGSTER_PROMETHEUS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DAGSTER_PROMETHEUS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DAGSTER_PROMETHEUS_TOKEN.sub(_dagster_prometheus_replace, text)
