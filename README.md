# مكتبة pytest_httpserver للغة APL

مكتبة pytest_httpserver للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pytest_httpserver`.

## التثبيت

```
عمار مكتبة تحميل pytest_httpserver
```

أو من داخل مشروعك:

```apl
استورد pytest_httpserver
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pytest_httpserver`، فلازم تكون متسطبة:

```
pip install pytest_httpserver
```

## الكلمات اللي بتضيفها

**113 عنصراً عربياً** (الدوال: 100، الثوابت: 13).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيتيست_هتبسيرفير_باك_باكيد_HTTP_سيرفير` | `pytest_httpserver.bake.BakedHTTPServer` | دالة |
| `بيتيست_هتبسيرفير_باك_باكيد_HTTP_سيرفير_باك` | `pytest_httpserver.bake.BakedHTTPServer.bake` | دالة |
| `بيتيست_هتبسيرفير_باك_باكيد_HTTP_سيرفير_يكسبيكت_ريكويست` | `pytest_httpserver.bake.BakedHTTPServer.expect_request` | دالة |
| `بيتيست_هتبسيرفير_باك_باكيد_HTTP_سيرفير_يكسبيكت_ورديريد_ريكويست` | `pytest_httpserver.bake.BakedHTTPServer.expect_ordered_request` | دالة |
| `بيتيست_هتبسيرفير_باك_باكيد_HTTP_سيرفير_يكسبيكت_ونيشوت_ريكويست` | `pytest_httpserver.bake.BakedHTTPServer.expect_oneshot_request` | دالة |
| `بيتيست_هتبسيرفير_بلوكينج_هتبسيرفير_بلوكينج_HTTP_سيرفير` | `pytest_httpserver.blocking_httpserver.BlockingHTTPServer` | دالة |
| `بيتيست_هتبسيرفير_بلوكينج_هتبسيرفير_بلوكينج_HTTP_سيرفير_اسيرت_ريكويست` | `pytest_httpserver.blocking_httpserver.BlockingHTTPServer.assert_request` | دالة |
| `بيتيست_هتبسيرفير_بلوكينج_هتبسيرفير_بلوكينج_HTTP_سيرفير_ديسباتش` | `pytest_httpserver.blocking_httpserver.BlockingHTTPServer.dispatch` | دالة |
| `بيتيست_هتبسيرفير_بلوكينج_هتبسيرفير_بلوكينج_ريكويست_هاندلير` | `pytest_httpserver.blocking_httpserver.BlockingRequestHandler` | دالة |
| `بيتيست_هتبسيرفير_بلوكينج_هتبسيرفير_بلوكينج_ريكويست_هاندلير_ريسبوند_ويث_ريسبونس` | `pytest_httpserver.blocking_httpserver.BlockingRequestHandler.respond_with_response` | دالة |
| `بيتيست_هتبسيرفير_بيتيست_بلوجين_بلوجين` | `pytest_httpserver.pytest_plugin.Plugin` | دالة |
| `بيتيست_هتبسيرفير_بيتيست_بلوجين_بلوجين_HTTP_سيرفير` | `pytest_httpserver.pytest_plugin.PluginHTTPServer` | دالة |
| `بيتيست_هتبسيرفير_بيتيست_بلوجين_بلوجين_HTTP_سيرفير_إيقاف` | `pytest_httpserver.pytest_plugin.PluginHTTPServer.stop` | دالة |
| `بيتيست_هتبسيرفير_بيتيست_بلوجين_بلوجين_HTTP_سيرفير_بدء` | `pytest_httpserver.pytest_plugin.PluginHTTPServer.start` | دالة |
| `بيتيست_هتبسيرفير_بيتيست_بلوجين_بيتيست_سيسيونفينيش` | `pytest_httpserver.pytest_plugin.pytest_sessionfinish` | دالة |
| `بيتيست_هتبسيرفير_بيتيست_بلوجين_جلب_هتبسيرفير_ليستين_ادريس` | `pytest_httpserver.pytest_plugin.get_httpserver_listen_address` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير` | `pytest_httpserver.httpserver.HTTPServer` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس` | `pytest_httpserver.httpserver.HTTPServerBase` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_أضف_اسيرتيون` | `pytest_httpserver.httpserver.HTTPServerBase.add_assertion` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_إنشاء_ماتشير` | `pytest_httpserver.httpserver.HTTPServerBase.create_matcher` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_إيقاف` | `pytest_httpserver.httpserver.HTTPServerBase.stop` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_ابليكاتيون` | `pytest_httpserver.httpserver.HTTPServerBase.application` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_امسح` | `pytest_httpserver.httpserver.HTTPServerBase.clear` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_امسح_اسيرتيونس` | `pytest_httpserver.httpserver.HTTPServerBase.clear_assertions` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_امسح_سجل` | `pytest_httpserver.httpserver.HTTPServerBase.clear_log` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_امسح_هاندلير_يرورس` | `pytest_httpserver.httpserver.HTTPServerBase.clear_handler_errors` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_بدء` | `pytest_httpserver.httpserver.HTTPServerBase.start` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_تشيك` | `pytest_httpserver.httpserver.HTTPServerBase.check` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_تشيك_اسيرتيونس` | `pytest_httpserver.httpserver.HTTPServerBase.check_assertions` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_تشيك_هاندلير_يرورس` | `pytest_httpserver.httpserver.HTTPServerBase.check_handler_errors` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_ثريد_تارجيت` | `pytest_httpserver.httpserver.HTTPServerBase.thread_target` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_ديسباتش` | `pytest_httpserver.httpserver.HTTPServerBase.dispatch` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_ريسبوند_نوهاندلير` | `pytest_httpserver.httpserver.HTTPServerBase.respond_nohandler` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_فورمات_هوست` | `pytest_httpserver.httpserver.HTTPServerBase.format_host` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_هل_رونينج` | `pytest_httpserver.httpserver.HTTPServerBase.is_running` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_ورل_فور` | `pytest_httpserver.httpserver.HTTPServerBase.url_for` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_أساس_ويث_تشيك` | `pytest_httpserver.httpserver.HTTPServerBase.with_check` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_اسيرت_ريكويست_ماد` | `pytest_httpserver.httpserver.HTTPServer.assert_request_made` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_امسح` | `pytest_httpserver.httpserver.HTTPServer.clear` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_امسح_كل_هاندليرس` | `pytest_httpserver.httpserver.HTTPServer.clear_all_handlers` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_انتظار` | `pytest_httpserver.httpserver.HTTPServer.wait` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_انتظار_فور_سيرفير_ريدي` | `pytest_httpserver.httpserver.HTTPServer.wait_for_server_ready` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_باك` | `pytest_httpserver.httpserver.HTTPServer.bake` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_بدء` | `pytest_httpserver.httpserver.HTTPServer.start` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_تكرار_ماتشينج_ريكويستس` | `pytest_httpserver.httpserver.HTTPServer.iter_matching_requests` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_جلب_ماتشينج_ريكويستس_عدد` | `pytest_httpserver.httpserver.HTTPServer.get_matching_requests_count` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_خطأ` | `pytest_httpserver.httpserver.HTTPServerError` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_ديسباتش` | `pytest_httpserver.httpserver.HTTPServer.dispatch` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_ريسبوند_بيرمانينت_فيلور` | `pytest_httpserver.httpserver.HTTPServer.respond_permanent_failure` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_ريسبوند_نوهاندلير` | `pytest_httpserver.httpserver.HTTPServer.respond_nohandler` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_فورمات_ماتشيرس` | `pytest_httpserver.httpserver.HTTPServer.format_matchers` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_يكسبيكت` | `pytest_httpserver.httpserver.HTTPServer.expect` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_يكسبيكت_ريكويست` | `pytest_httpserver.httpserver.HTTPServer.expect_request` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_يكسبيكت_ورديريد_ريكويست` | `pytest_httpserver.httpserver.HTTPServer.expect_ordered_request` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_يكسبيكت_ونيشوت_ريكويست` | `pytest_httpserver.httpserver.HTTPServer.expect_oneshot_request` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_URI_باتيرن` | `pytest_httpserver.httpserver.URIPattern` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_URI_باتيرن_طابق` | `pytest_httpserver.httpserver.URIPattern.match` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_بولين_كويري_ماتشير` | `pytest_httpserver.httpserver.BooleanQueryMatcher` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_بولين_كويري_ماتشير_جلب_كومبارينج_قيم` | `pytest_httpserver.httpserver.BooleanQueryMatcher.get_comparing_values` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_خطأ` | `pytest_httpserver.httpserver.Error` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_ماتشير` | `pytest_httpserver.httpserver.RequestMatcher` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_ماتشير_طابق` | `pytest_httpserver.httpserver.RequestMatcher.match` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_ماتشير_طابق_بيانات` | `pytest_httpserver.httpserver.RequestMatcher.match_data` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_ماتشير_طابق_بيانات_فورم` | `pytest_httpserver.httpserver.RequestMatcher.match_data_form` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_ماتشير_طابق_جسون` | `pytest_httpserver.httpserver.RequestMatcher.match_json` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_ماتشير_طابق_وري` | `pytest_httpserver.httpserver.RequestMatcher.match_uri` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_ماتشير_فرق` | `pytest_httpserver.httpserver.RequestMatcher.difference` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_ماتشير_كوارجس` | `pytest_httpserver.httpserver.RequestMatcherKwargs` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_هاندلير` | `pytest_httpserver.httpserver.RequestHandler` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_هاندلير_أساس` | `pytest_httpserver.httpserver.RequestHandlerBase` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_هاندلير_أساس_ريسبوند_ويث_بيانات` | `pytest_httpserver.httpserver.RequestHandlerBase.respond_with_data` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_هاندلير_أساس_ريسبوند_ويث_جسون` | `pytest_httpserver.httpserver.RequestHandlerBase.respond_with_json` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_هاندلير_أساس_ريسبوند_ويث_ريسبونس` | `pytest_httpserver.httpserver.RequestHandlerBase.respond_with_response` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_هاندلير_ريسبوند` | `pytest_httpserver.httpserver.RequestHandler.respond` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_هاندلير_ريسبوند_ويث_ريسبونس` | `pytest_httpserver.httpserver.RequestHandler.respond_with_response` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_هاندلير_ريسبوند_ويث_هاندلير` | `pytest_httpserver.httpserver.RequestHandler.respond_with_handler` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_هاندلير_قائمة` | `pytest_httpserver.httpserver.RequestHandlerList` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_هاندلير_قائمة_طابق` | `pytest_httpserver.httpserver.RequestHandlerList.match` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_ريكويست_هاندلير_ويث_بوست_هوك` | `pytest_httpserver.httpserver.RequestHandler.with_post_hook` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_كاس_ينسينسيتيف_هيدير_قيمة_ماتشير` | `pytest_httpserver.httpserver.CaseInsensitiveHeaderValueMatcher` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_كويري_ماتشير` | `pytest_httpserver.httpserver.QueryMatcher` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_كويري_ماتشير_جلب_كومبارينج_قيم` | `pytest_httpserver.httpserver.QueryMatcher.get_comparing_values` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_كويري_ماتشير_طابق` | `pytest_httpserver.httpserver.QueryMatcher.match` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_مابينج_كويري_ماتشير` | `pytest_httpserver.httpserver.MappingQueryMatcher` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_مابينج_كويري_ماتشير_جلب_كومبارينج_قيم` | `pytest_httpserver.httpserver.MappingQueryMatcher.get_comparing_values` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_نص_كويري_ماتشير` | `pytest_httpserver.httpserver.StringQueryMatcher` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_نص_كويري_ماتشير_جلب_كومبارينج_قيم` | `pytest_httpserver.httpserver.StringQueryMatcher.get_comparing_values` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_نو_ميثود_فاوند_فور_ماتشينج_هيدير_قيمة_خطأ` | `pytest_httpserver.httpserver.NoMethodFoundForMatchingHeaderValueError` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_نو_هاندلير_خطأ` | `pytest_httpserver.httpserver.NoHandlerError` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_هاندلير_نوع` | `pytest_httpserver.httpserver.HandlerType` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_هيدير_قيمة_ماتشير` | `pytest_httpserver.httpserver.HeaderValueMatcher` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_هيدير_قيمة_ماتشير_افتراضي_هيدير_قيمة_ماتشير` | `pytest_httpserver.httpserver.HeaderValueMatcher.default_header_value_matcher` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_هيدير_قيمة_ماتشير_اوثوريزاتيون_هيدير_قيمة_ماتشير` | `pytest_httpserver.httpserver.HeaderValueMatcher.authorization_header_value_matcher` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_ونديفينيد` | `pytest_httpserver.httpserver.Undefined` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_ويتينج` | `pytest_httpserver.httpserver.Waiting` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_ويتينج_سيتينجس` | `pytest_httpserver.httpserver.WaitingSettings` | دالة |
| `بيتيست_هتبسيرفير_هتبسيرفير_ويتينج_كومبليت` | `pytest_httpserver.httpserver.Waiting.complete` | دالة |
| `بيتيست_هتبسيرفير_هوكس_تأخير` | `pytest_httpserver.hooks.Delay` | دالة |
| `بيتيست_هتبسيرفير_هوكس_جارباج` | `pytest_httpserver.hooks.Garbage` | دالة |
| `بيتيست_هتبسيرفير_هوكس_سلسلة` | `pytest_httpserver.hooks.Chain` | دالة |
| `بيتيست_هتبسيرفير_URI_افتراضي` | `pytest_httpserver.URI_DEFAULT` | ثابت |
| `بيتيست_هتبسيرفير_باك_TYPE_تشيكينج` | `pytest_httpserver.bake.TYPE_CHECKING` | ثابت |
| `بيتيست_هتبسيرفير_بلوكينج_هتبسيرفير_TYPE_تشيكينج` | `pytest_httpserver.blocking_httpserver.TYPE_CHECKING` | ثابت |
| `بيتيست_هتبسيرفير_بلوكينج_هتبسيرفير_بلوكينج_HTTP_سيرفير_افتراضي_ليستين_HOST` | `pytest_httpserver.blocking_httpserver.BlockingHTTPServer.DEFAULT_LISTEN_HOST` | ثابت |
| `بيتيست_هتبسيرفير_بلوكينج_هتبسيرفير_بلوكينج_HTTP_سيرفير_افتراضي_ليستين_PORT` | `pytest_httpserver.blocking_httpserver.BlockingHTTPServer.DEFAULT_LISTEN_PORT` | ثابت |
| `بيتيست_هتبسيرفير_بلوكينج_هتبسيرفير_ميثود_ALL` | `pytest_httpserver.blocking_httpserver.METHOD_ALL` | ثابت |
| `بيتيست_هتبسيرفير_بيتيست_بلوجين_TYPE_تشيكينج` | `pytest_httpserver.pytest_plugin.TYPE_CHECKING` | ثابت |
| `بيتيست_هتبسيرفير_ميثود_ALL` | `pytest_httpserver.METHOD_ALL` | ثابت |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_افتراضي_ليستين_HOST` | `pytest_httpserver.httpserver.HTTPServer.DEFAULT_LISTEN_HOST` | ثابت |
| `بيتيست_هتبسيرفير_هتبسيرفير_HTTP_سيرفير_افتراضي_ليستين_PORT` | `pytest_httpserver.httpserver.HTTPServer.DEFAULT_LISTEN_PORT` | ثابت |
| `بيتيست_هتبسيرفير_هتبسيرفير_TYPE_تشيكينج` | `pytest_httpserver.httpserver.TYPE_CHECKING` | ثابت |
| `بيتيست_هتبسيرفير_هتبسيرفير_URI_افتراضي` | `pytest_httpserver.httpserver.URI_DEFAULT` | ثابت |
| `بيتيست_هتبسيرفير_هتبسيرفير_ميثود_ALL` | `pytest_httpserver.httpserver.METHOD_ALL` | ثابت |
