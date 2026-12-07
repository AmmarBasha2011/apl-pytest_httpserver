"""مولّد تلقائياً — مكتبة pytest_httpserver لـ APL.

مكتبة pytest_httpserver للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_httpserver، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_HTTPSERVER_FUNCS = {
    "بيتيست_هتبسيرفير_باك_باكيد_HTTP_سيرفير": "pytest_httpserver.bake.BakedHTTPServer",
    "بيتيست_هتبسيرفير_باك_باكيد_HTTP_سيرفير_باك": "pytest_httpserver.bake.BakedHTTPServer.bake",
    "بيتيست_هتبسيرفير_باك_باكيد_HTTP_سيرفير_يكسبيكت_ريكويست": "pytest_httpserver.bake.BakedHTTPServer.expect_request",
    "بيتيست_هتبسيرفير_باك_باكيد_HTTP_سيرفير_يكسبيكت_ورديريد_ريكويست": "pytest_httpserver.bake.BakedHTTPServer.expect_ordered_request",
    "بيتيست_هتبسيرفير_باك_باكيد_HTTP_سيرفير_يكسبيكت_ونيشوت_ريكويست": "pytest_httpserver.bake.BakedHTTPServer.expect_oneshot_request",
    "بيتيست_هتبسيرفير_بلوكينج_هتبسيرفير_بلوكينج_HTTP_سيرفير": "pytest_httpserver.blocking_httpserver.BlockingHTTPServer",
    "بيتيست_هتبسيرفير_بلوكينج_هتبسيرفير_بلوكينج_HTTP_سيرفير_اسيرت_ريكويست": "pytest_httpserver.blocking_httpserver.BlockingHTTPServer.assert_request",
    "بيتيست_هتبسيرفير_بلوكينج_هتبسيرفير_بلوكينج_HTTP_سيرفير_ديسباتش": "pytest_httpserver.blocking_httpserver.BlockingHTTPServer.dispatch",
    "بيتيست_هتبسيرفير_بلوكينج_هتبسيرفير_بلوكينج_ريكويست_هاندلير": "pytest_httpserver.blocking_httpserver.BlockingRequestHandler",
    "بيتيست_هتبسيرفير_بلوكينج_هتبسيرفير_بلوكينج_ريكويست_هاندلير_ريسبوند_ويث_ريسبونس": "pytest_httpserver.blocking_httpserver.BlockingRequestHandler.respond_with_response",
    "بيتيست_هتبسيرفير_بيتيست_بلوجين_بلوجين": "pytest_httpserver.pytest_plugin.Plugin",
    "بيتيست_هتبسيرفير_بيتيست_بلوجين_بلوجين_HTTP_سيرفير": "pytest_httpserver.pytest_plugin.PluginHTTPServer",
    "بيتيست_هتبسيرفير_بيتيست_بلوجين_بلوجين_HTTP_سيرفير_إيقاف": "pytest_httpserver.pytest_plugin.PluginHTTPServer.stop",
    "بيتيست_هتبسيرفير_بيتيست_بلوجين_بلوجين_HTTP_سيرفير_بدء": "pytest_httpserver.pytest_plugin.PluginHTTPServer.start",
    "بيتيست_هتبسيرفير_بيتيست_بلوجين_بيتيست_سيسيونفينيش": "pytest_httpserver.pytest_plugin.pytest_sessionfinish",
    "بيتيست_هتبسيرفير_بيتيست_بلوجين_جلب_هتبسيرفير_ليستين_ادريس": "pytest_httpserver.pytest_plugin.get_httpserver_listen_address",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير": "pytest_httpserver.httpserver.HTTPServer",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس": "pytest_httpserver.httpserver.HTTPServerBase",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_أضف_اسيرتيون": "pytest_httpserver.httpserver.HTTPServerBase.add_assertion",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_إنشاء_ماتشير": "pytest_httpserver.httpserver.HTTPServerBase.create_matcher",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_إيقاف": "pytest_httpserver.httpserver.HTTPServerBase.stop",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_ابليكاتيون": "pytest_httpserver.httpserver.HTTPServerBase.application",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_امسح": "pytest_httpserver.httpserver.HTTPServerBase.clear",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_امسح_اسيرتيونس": "pytest_httpserver.httpserver.HTTPServerBase.clear_assertions",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_امسح_سجل": "pytest_httpserver.httpserver.HTTPServerBase.clear_log",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_امسح_هاندلير_يرورس": "pytest_httpserver.httpserver.HTTPServerBase.clear_handler_errors",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_بدء": "pytest_httpserver.httpserver.HTTPServerBase.start",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_تشيك": "pytest_httpserver.httpserver.HTTPServerBase.check",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_تشيك_اسيرتيونس": "pytest_httpserver.httpserver.HTTPServerBase.check_assertions",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_تشيك_هاندلير_يرورس": "pytest_httpserver.httpserver.HTTPServerBase.check_handler_errors",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_ثريد_تارجيت": "pytest_httpserver.httpserver.HTTPServerBase.thread_target",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_ديسباتش": "pytest_httpserver.httpserver.HTTPServerBase.dispatch",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_ريسبوند_نوهاندلير": "pytest_httpserver.httpserver.HTTPServerBase.respond_nohandler",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_فورمات_هوست": "pytest_httpserver.httpserver.HTTPServerBase.format_host",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_هل_رونينج": "pytest_httpserver.httpserver.HTTPServerBase.is_running",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_ورل_فور": "pytest_httpserver.httpserver.HTTPServerBase.url_for",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_ويث_تشيك": "pytest_httpserver.httpserver.HTTPServerBase.with_check",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_اسيرت_ريكويست_ماد": "pytest_httpserver.httpserver.HTTPServer.assert_request_made",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_امسح": "pytest_httpserver.httpserver.HTTPServer.clear",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_امسح_كل_هاندليرس": "pytest_httpserver.httpserver.HTTPServer.clear_all_handlers",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_انتظار": "pytest_httpserver.httpserver.HTTPServer.wait",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_انتظار_فور_سيرفير_ريدي": "pytest_httpserver.httpserver.HTTPServer.wait_for_server_ready",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_باك": "pytest_httpserver.httpserver.HTTPServer.bake",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_بدء": "pytest_httpserver.httpserver.HTTPServer.start",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_تكرار_ماتشينج_ريكويستس": "pytest_httpserver.httpserver.HTTPServer.iter_matching_requests",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_جلب_ماتشينج_ريكويستس_عدد": "pytest_httpserver.httpserver.HTTPServer.get_matching_requests_count",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_خطأ": "pytest_httpserver.httpserver.HTTPServerError",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_ديسباتش": "pytest_httpserver.httpserver.HTTPServer.dispatch",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_ريسبوند_بيرمانينت_فيلور": "pytest_httpserver.httpserver.HTTPServer.respond_permanent_failure",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_ريسبوند_نوهاندلير": "pytest_httpserver.httpserver.HTTPServer.respond_nohandler",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_فورمات_ماتشيرس": "pytest_httpserver.httpserver.HTTPServer.format_matchers",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_يكسبيكت": "pytest_httpserver.httpserver.HTTPServer.expect",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_يكسبيكت_ريكويست": "pytest_httpserver.httpserver.HTTPServer.expect_request",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_يكسبيكت_ورديريد_ريكويست": "pytest_httpserver.httpserver.HTTPServer.expect_ordered_request",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_يكسبيكت_ونيشوت_ريكويست": "pytest_httpserver.httpserver.HTTPServer.expect_oneshot_request",
    "بيتيست_هتبسيرفير_هتبسيرفير_URI_باتيرن": "pytest_httpserver.httpserver.URIPattern",
    "بيتيست_هتبسيرفير_هتبسيرفير_URI_باتيرن_طابق": "pytest_httpserver.httpserver.URIPattern.match",
    "بيتيست_هتبسيرفير_هتبسيرفير_بولين_كويري_ماتشير": "pytest_httpserver.httpserver.BooleanQueryMatcher",
    "بيتيست_هتبسيرفير_هتبسيرفير_بولين_كويري_ماتشير_جلب_كومبارينج_قيم": "pytest_httpserver.httpserver.BooleanQueryMatcher.get_comparing_values",
    "بيتيست_هتبسيرفير_هتبسيرفير_خطأ": "pytest_httpserver.httpserver.Error",
    "بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_ماتشير": "pytest_httpserver.httpserver.RequestMatcher",
    "بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_ماتشير_طابق": "pytest_httpserver.httpserver.RequestMatcher.match",
    "بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_ماتشير_طابق_بيانات": "pytest_httpserver.httpserver.RequestMatcher.match_data",
    "بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_ماتشير_طابق_بيانات_فورم": "pytest_httpserver.httpserver.RequestMatcher.match_data_form",
    "بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_ماتشير_طابق_جسون": "pytest_httpserver.httpserver.RequestMatcher.match_json",
    "بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_ماتشير_طابق_وري": "pytest_httpserver.httpserver.RequestMatcher.match_uri",
    "بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_ماتشير_فرق": "pytest_httpserver.httpserver.RequestMatcher.difference",
    "بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_ماتشير_كوارجس": "pytest_httpserver.httpserver.RequestMatcherKwargs",
    "بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_هاندلير": "pytest_httpserver.httpserver.RequestHandler",
    "بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_هاندلير_أساس": "pytest_httpserver.httpserver.RequestHandlerBase",
    "بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_هاندلير_أساس_ريسبوند_ويث_بيانات": "pytest_httpserver.httpserver.RequestHandlerBase.respond_with_data",
    "بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_هاندلير_أساس_ريسبوند_ويث_جسون": "pytest_httpserver.httpserver.RequestHandlerBase.respond_with_json",
    "بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_هاندلير_أساس_ريسبوند_ويث_ريسبونس": "pytest_httpserver.httpserver.RequestHandlerBase.respond_with_response",
    "بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_هاندلير_ريسبوند": "pytest_httpserver.httpserver.RequestHandler.respond",
    "بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_هاندلير_ريسبوند_ويث_ريسبونس": "pytest_httpserver.httpserver.RequestHandler.respond_with_response",
    "بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_هاندلير_ريسبوند_ويث_هاندلير": "pytest_httpserver.httpserver.RequestHandler.respond_with_handler",
    "بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_هاندلير_قائمة": "pytest_httpserver.httpserver.RequestHandlerList",
    "بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_هاندلير_قائمة_طابق": "pytest_httpserver.httpserver.RequestHandlerList.match",
    "بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_هاندلير_ويث_بوست_هوك": "pytest_httpserver.httpserver.RequestHandler.with_post_hook",
    "بيتيست_هتبسيرفير_هتبسيرفير_كاس_ينسينسيتيف_هيدير_قيمة_ماتشير": "pytest_httpserver.httpserver.CaseInsensitiveHeaderValueMatcher",
    "بيتيست_هتبسيرفير_هتبسيرفير_كويري_ماتشير": "pytest_httpserver.httpserver.QueryMatcher",
    "بيتيست_هتبسيرفير_هتبسيرفير_كويري_ماتشير_جلب_كومبارينج_قيم": "pytest_httpserver.httpserver.QueryMatcher.get_comparing_values",
    "بيتيست_هتبسيرفير_هتبسيرفير_كويري_ماتشير_طابق": "pytest_httpserver.httpserver.QueryMatcher.match",
    "بيتيست_هتبسيرفير_هتبسيرفير_مابينج_كويري_ماتشير": "pytest_httpserver.httpserver.MappingQueryMatcher",
    "بيتيست_هتبسيرفير_هتبسيرفير_مابينج_كويري_ماتشير_جلب_كومبارينج_قيم": "pytest_httpserver.httpserver.MappingQueryMatcher.get_comparing_values",
    "بيتيست_هتبسيرفير_هتبسيرفير_نص_كويري_ماتشير": "pytest_httpserver.httpserver.StringQueryMatcher",
    "بيتيست_هتبسيرفير_هتبسيرفير_نص_كويري_ماتشير_جلب_كومبارينج_قيم": "pytest_httpserver.httpserver.StringQueryMatcher.get_comparing_values",
    "بيتيست_هتبسيرفير_هتبسيرفير_نو_ميثود_فاوند_فور_ماتشينج_هيدير_قيمة_خطأ": "pytest_httpserver.httpserver.NoMethodFoundForMatchingHeaderValueError",
    "بيتيست_هتبسيرفير_هتبسيرفير_نو_هاندلير_خطأ": "pytest_httpserver.httpserver.NoHandlerError",
    "بيتيست_هتبسيرفير_هتبسيرفير_هاندلير_نوع": "pytest_httpserver.httpserver.HandlerType",
    "بيتيست_هتبسيرفير_هتبسيرفير_هيدير_قيمة_ماتشير": "pytest_httpserver.httpserver.HeaderValueMatcher",
    "بيتيست_هتبسيرفير_هتبسيرفير_هيدير_قيمة_ماتشير_افتراضي_هيدير_قيمة_ماتشير": "pytest_httpserver.httpserver.HeaderValueMatcher.default_header_value_matcher",
    "بيتيست_هتبسيرفير_هتبسيرفير_هيدير_قيمة_ماتشير_اوثوريزاتيون_هيدير_قيمة_ماتشير": "pytest_httpserver.httpserver.HeaderValueMatcher.authorization_header_value_matcher",
    "بيتيست_هتبسيرفير_هتبسيرفير_ونديفينيد": "pytest_httpserver.httpserver.Undefined",
    "بيتيست_هتبسيرفير_هتبسيرفير_ويتينج": "pytest_httpserver.httpserver.Waiting",
    "بيتيست_هتبسيرفير_هتبسيرفير_ويتينج_سيتينجس": "pytest_httpserver.httpserver.WaitingSettings",
    "بيتيست_هتبسيرفير_هتبسيرفير_ويتينج_كومبليت": "pytest_httpserver.httpserver.Waiting.complete",
    "بيتيست_هتبسيرفير_هوكس_تأخير": "pytest_httpserver.hooks.Delay",
    "بيتيست_هتبسيرفير_هوكس_جارباج": "pytest_httpserver.hooks.Garbage",
    "بيتيست_هتبسيرفير_هوكس_سلسلة": "pytest_httpserver.hooks.Chain",
}

PYTEST_HTTPSERVER_CONSTS = {
    "بيتيست_هتبسيرفير_URI_افتراضي": "pytest_httpserver.URI_DEFAULT",
    "بيتيست_هتبسيرفير_باك_TYPE_تشيكينج": "pytest_httpserver.bake.TYPE_CHECKING",
    "بيتيست_هتبسيرفير_بلوكينج_هتبسيرفير_TYPE_تشيكينج": "pytest_httpserver.blocking_httpserver.TYPE_CHECKING",
    "بيتيست_هتبسيرفير_بلوكينج_هتبسيرفير_بلوكينج_HTTP_سيرفير_افتراضي_ليستين_HOST": "pytest_httpserver.blocking_httpserver.BlockingHTTPServer.DEFAULT_LISTEN_HOST",
    "بيتيست_هتبسيرفير_بلوكينج_هتبسيرفير_بلوكينج_HTTP_سيرفير_افتراضي_ليستين_PORT": "pytest_httpserver.blocking_httpserver.BlockingHTTPServer.DEFAULT_LISTEN_PORT",
    "بيتيست_هتبسيرفير_بلوكينج_هتبسيرفير_ميثود_ALL": "pytest_httpserver.blocking_httpserver.METHOD_ALL",
    "بيتيست_هتبسيرفير_بيتيست_بلوجين_TYPE_تشيكينج": "pytest_httpserver.pytest_plugin.TYPE_CHECKING",
    "بيتيست_هتبسيرفير_ميثود_ALL": "pytest_httpserver.METHOD_ALL",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_افتراضي_ليستين_HOST": "pytest_httpserver.httpserver.HTTPServer.DEFAULT_LISTEN_HOST",
    "بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_افتراضي_ليستين_PORT": "pytest_httpserver.httpserver.HTTPServer.DEFAULT_LISTEN_PORT",
    "بيتيست_هتبسيرفير_هتبسيرفير_TYPE_تشيكينج": "pytest_httpserver.httpserver.TYPE_CHECKING",
    "بيتيست_هتبسيرفير_هتبسيرفير_URI_افتراضي": "pytest_httpserver.httpserver.URI_DEFAULT",
    "بيتيست_هتبسيرفير_هتبسيرفير_ميثود_ALL": "pytest_httpserver.httpserver.METHOD_ALL",
}

IMPORT_MODULES = ['pytest_httpserver', 'pytest_httpserver.bake', 'pytest_httpserver.blocking_httpserver', 'pytest_httpserver.hooks', 'pytest_httpserver.httpserver', 'pytest_httpserver.pytest_plugin']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_httpserver)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_HTTPSERVER_HELP = [
    "# pytest_httpserver - مكتبة pytest_httpserver للغة APL",
]

_PYTEST_HTTPSERVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_httpserver_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_HTTPSERVER_CONSTS:
        return PYTEST_HTTPSERVER_CONSTS[word]
    if word in PYTEST_HTTPSERVER_FUNCS:
        return PYTEST_HTTPSERVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_HTTPSERVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_HTTPSERVER_TOKEN.sub(_pytest_httpserver_replace, text)
