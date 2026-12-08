"""مولّد تلقائياً — مكتبة dlabel لـ APL.

مكتبة dlabel للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dlabel، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DLABEL_FUNCS = {
    "دلابيل_ترايفيك_اباتش_أدرج_2_ف": "dlabel.traefik.apache_insert2vf",
    "دلابيل_ترايفيك_ترايفيك_2_اباتش": "dlabel.traefik.traefik2apache",
    "دلابيل_ترايفيك_ترايفيك_2_نجينكس": "dlabel.traefik.traefik2nginx",
    "دلابيل_ترايفيك_ترايفيك_فرّغ": "dlabel.traefik.traefik_dump",
    "دلابيل_ترايفيك_ترايفيك_كونتينير_إعداد": "dlabel.traefik.traefik_container_config",
    "دلابيل_ترايفيك_ترايفيك_لابيل_إعداد": "dlabel.traefik.traefik_label_config",
    "دلابيل_ترايفيك_جد_بلوك": "dlabel.traefik.find_block",
    "دلابيل_ترايفيك_جد_سيرفير_بلوك": "dlabel.traefik.find_server_block",
    "دلابيل_ترايفيك_جلب_باكيند": "dlabel.traefik.get_backend",
    "دلابيل_ترايفيك_دونلود_فيليس": "dlabel.traefik.download_files",
    "دلابيل_ترايفيك_رول_2_لوكاتيونكي": "dlabel.traefik.rule2locationkey",
    "دلابيل_ترايفيك_كونف_ادبريفيكس_ميدليوار": "dlabel.traefik_conf.AddprefixMiddleware",
    "دلابيل_ترايفيك_كونف_اكسيس_سجل_إعداد": "dlabel.traefik_conf.AccessLogConfig",
    "دلابيل_ترايفيك_كونف_اكسيس_سجل_فيلد": "dlabel.traefik_conf.AccessLogField",
    "دلابيل_ترايفيك_كونف_بروفيدير_إعداد": "dlabel.traefik_conf.ProviderConfig",
    "دلابيل_ترايفيك_كونف_ترايفيك_إعداد": "dlabel.traefik_conf.TraefikConfig",
    "دلابيل_ترايفيك_كونف_تلس_إعداد": "dlabel.traefik_conf.TlsConfig",
    "دلابيل_ترايفيك_كونف_تلس_سيرت": "dlabel.traefik_conf.TlsCert",
    "دلابيل_ترايفيك_كونف_ستريبريفيكس_ميدليوار": "dlabel.traefik_conf.StripprefixMiddleware",
    "دلابيل_ترايفيك_كونف_ستريبريفيكسريجيكس_ميدليوار": "dlabel.traefik_conf.StripprefixregexMiddleware",
    "دلابيل_ترايفيك_كونف_ستور_سيرت": "dlabel.traefik_conf.StoreCert",
    "دلابيل_ترايفيك_كونف_سيرت_ملف": "dlabel.traefik_conf.CertFile",
    "دلابيل_ترايفيك_كونف_كسف_قائمة": "dlabel.traefik_conf.csv_list",
    "دلابيل_ترايفيك_كونف_كومبريس_ميدليوار": "dlabel.traefik_conf.CompressMiddleware",
    "دلابيل_ترايفيك_كونف_ملف_بروفيدير": "dlabel.traefik_conf.FileProvider",
    "دلابيل_ترايفيك_كونف_موديل": "dlabel.traefik_conf.Model",
    "دلابيل_ترايفيك_كونف_موديل_سيتبيادر": "dlabel.traefik_conf.Model.setbyaddr",
    "دلابيل_ترايفيك_كونف_موديل_ميرج": "dlabel.traefik_conf.Model.merge",
    "دلابيل_ترايفيك_كونف_هتب_إعداد": "dlabel.traefik_conf.HttpConfig",
    "دلابيل_ترايفيك_كونف_هتب_حمّل_بالانسير": "dlabel.traefik_conf.HttpLoadBalancer",
    "دلابيل_ترايفيك_كونف_هتب_حمّل_بالانسير_سيرفير": "dlabel.traefik_conf.HttpLoadBalancerServer",
    "دلابيل_ترايفيك_كونف_هتب_حمّل_بالانسير_سيرفيرس": "dlabel.traefik_conf.HttpLoadBalancerServers",
    "دلابيل_ترايفيك_كونف_هتب_راوتير": "dlabel.traefik_conf.HttpRouter",
    "دلابيل_ترايفيك_كونف_هتب_سيرفيك": "dlabel.traefik_conf.HttpService",
    "دلابيل_ترايفيك_كونف_هتب_ميدليوار": "dlabel.traefik_conf.HttpMiddleware",
    "دلابيل_ترايفيك_كونف_هيديرس_ميدليوار": "dlabel.traefik_conf.HeadersMiddleware",
    "دلابيل_ترايفيك_كونف_ينتريبوينت_إعداد": "dlabel.traefik_conf.EntrypointConfig",
    "دلابيل_ترايفيك_كونف_ينتريبوينت_هتب": "dlabel.traefik_conf.EntrypointHttp",
    "دلابيل_ترايفيك_كونف_ينتريبوينت_هتب_2": "dlabel.traefik_conf.EntrypointHttp2",
    "دلابيل_ترايفيك_كونف_ينتريبوينت_هتب_3": "dlabel.traefik_conf.EntrypointHttp3",
    "دلابيل_ترايفيك_ميدليوار_2_اباتش": "dlabel.traefik.middleware2apache",
    "دلابيل_ترايفيك_ميدليوار_2_نجينكس": "dlabel.traefik.middleware2nginx",
    "دلابيل_ترايفيك_ميدليوار_كومبريس": "dlabel.traefik.middleware_compress",
    "دلابيل_ترايفيك_ميدليوار_كومبريس_اباتش": "dlabel.traefik.middleware_compress_apache",
    "دلابيل_ترايفيك_ميدليوار_هيديرس": "dlabel.traefik.middleware_headers",
    "دلابيل_ترايفيك_ميدليوار_هيديرس_اباتش": "dlabel.traefik.middleware_headers_apache",
    "دلابيل_كومبوس_انسخ_فيليس": "dlabel.compose.copy_files",
    "دلابيل_كومبوس_بورتماب_2_كومبوس": "dlabel.compose.portmap2compose",
    "دلابيل_كومبوس_كومبوس": "dlabel.compose.compose",
    "دلابيل_كومبوس_كونفديكت": "dlabel.compose.convdict",
    "دلابيل_كومبوس_كونفديكت_ديفير": "dlabel.compose.convdict_differ",
    "دلابيل_كومبوس_ينفليست_2_طبّق": "dlabel.compose.envlist2map",
    "دلابيل_مين_دوكير_خيار": "dlabel.main.docker_option",
    "دلابيل_مين_سرون": "dlabel.main.srun",
    "دلابيل_مين_فورمات_خيار": "dlabel.main.format_option",
    "دلابيل_مين_فيربوس_خيار": "dlabel.main.verbose_option",
    "دلابيل_مين_ويبسيرفير_خيار": "dlabel.main.webserver_option",
    "دلابيل_مين_ويبسيرفير_شغّل": "dlabel.main.webserver_run",
}

DLABEL_CONSTS = {
    "دلابيل_فيرسيون_فيرسيون": "dlabel.version.VERSION",
    "دلابيل_مين_فيرسيون": "dlabel.main.VERSION",
}

IMPORT_MODULES = ['dlabel', 'dlabel.compose', 'dlabel.main', 'dlabel.traefik', 'dlabel.traefik_conf', 'dlabel.version']
IMPORT_CHECK = r"(?<![\w.])(?:dlabel)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DLABEL_HELP = [
    "# dlabel - مكتبة dlabel للغة APL",
]

_DLABEL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dlabel_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DLABEL_CONSTS:
        return DLABEL_CONSTS[word]
    if word in DLABEL_FUNCS:
        return DLABEL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DLABEL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DLABEL_TOKEN.sub(_dlabel_replace, text)
