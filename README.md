# مكتبة feedparser للغة APL

مكتبة feedparser للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `feedparser`.

## التثبيت

```
عمار مكتبة تحميل feedparser
```

أو من داخل مشروعك:

```apl
استورد feedparser
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `feedparser`، فلازم تكون متسطبة:

```
pip install feedparser
```

## الكلمات اللي بتضيفها

**43 عنصراً عربياً** (الدوال: 33، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فيدبارسير_ابي_بارس` | `feedparser.api.parse` | دالة |
| `فيدبارسير_ابي_صارم_فيد_بارسير` | `feedparser.api.StrictFeedParser` | دالة |
| `فيدبارسير_ابي_لوس_فيد_بارسير` | `feedparser.api.LooseFeedParser` | دالة |
| `فيدبارسير_داتيتيميس_ريجيستير_تاريخ_هاندلير` | `feedparser.datetimes.registerDateHandler` | دالة |
| `فيدبارسير_سانيتيزير_ريبلاك_دوكتيب` | `feedparser.sanitizer.replace_doctype` | دالة |
| `فيدبارسير_سجمل_نهاية_براكيت_طابق` | `feedparser.sgml.EndBracketMatch` | دالة |
| `فيدبارسير_سجمل_نهاية_براكيت_طابق_بدء` | `feedparser.sgml.EndBracketMatch.start` | دالة |
| `فيدبارسير_ناميسباسيس_ادمين_ناميسباك` | `feedparser.namespaces.admin.Namespace` | دالة |
| `فيدبارسير_ناميسباسيس_بسك_ناميسباك` | `feedparser.namespaces.psc.Namespace` | دالة |
| `فيدبارسير_ناميسباسيس_جيورس_ناميسباك` | `feedparser.namespaces.georss.Namespace` | دالة |
| `فيدبارسير_ناميسباسيس_دك_ناميسباك` | `feedparser.namespaces.dc.Namespace` | دالة |
| `فيدبارسير_ناميسباسيس_ك_ناميسباك` | `feedparser.namespaces.cc.Namespace` | دالة |
| `فيدبارسير_ناميسباسيس_ميديارس_ناميسباك` | `feedparser.namespaces.mediarss.Namespace` | دالة |
| `فيدبارسير_ناميسباسيس_يتونيس_ناميسباك` | `feedparser.namespaces.itunes.Namespace` | دالة |
| `فيدبارسير_هتب_جلب` | `feedparser.http.get` | دالة |
| `فيدبارسير_وتيل_فيد_بارسير_قاموس` | `feedparser.util.FeedParserDict` | دالة |
| `فيدبارسير_وتيل_فيد_بارسير_قاموس_جلب` | `feedparser.util.FeedParserDict.get` | دالة |
| `فيدبارسير_وتيل_فيد_بارسير_قاموس_ضبط_افتراضي` | `feedparser.util.FeedParserDict.setdefault` | دالة |
| `فيدبارسير_وتيل_فيد_بارسير_قاموس_يملك_مفتاح` | `feedparser.util.FeedParserDict.has_key` | دالة |
| `فيدبارسير_ورلس_ريسولف_ريلاتيف_وريس` | `feedparser.urls.resolve_relative_uris` | دالة |
| `فيدبارسير_ورلس_ريلاتيف_URI_ريسولفير` | `feedparser.urls.RelativeURIResolver` | دالة |
| `فيدبارسير_ورلس_ريلاتيف_URI_ريسولفير_ريسولف_وري` | `feedparser.urls.RelativeURIResolver.resolve_uri` | دالة |
| `فيدبارسير_ورلس_ريلاتيف_URI_ريسولفير_ونكنون_ستارتاج` | `feedparser.urls.RelativeURIResolver.unknown_starttag` | دالة |
| `فيدبارسير_ورلس_كونفيرت_إلى_يدن` | `feedparser.urls.convert_to_idn` | دالة |
| `فيدبارسير_ورلس_ماك_ساف_ابسولوت_وري` | `feedparser.urls.make_safe_absolute_uri` | دالة |
| `فيدبارسير_يكسيبتيونس_تشاراكتير_ينكودينج_وفيريد` | `feedparser.exceptions.CharacterEncodingOverride` | دالة |
| `فيدبارسير_يكسيبتيونس_تشاراكتير_ينكودينج_ونكنون` | `feedparser.exceptions.CharacterEncodingUnknown` | دالة |
| `فيدبارسير_يكسيبتيونس_ثينجس_نوبودي_كاريس_اباوت_بوت_مي` | `feedparser.exceptions.ThingsNobodyCaresAboutButMe` | دالة |
| `فيدبارسير_يكسيبتيونس_نون_XML_كونتينت_نوع` | `feedparser.exceptions.NonXMLContentType` | دالة |
| `فيدبارسير_يكسيبتيونس_ونديكلاريد_ناميسباك` | `feedparser.exceptions.UndeclaredNamespace` | دالة |
| `فيدبارسير_ينكودينجس_بارس_كونتينت_نوع` | `feedparser.encodings.parse_content_type` | دالة |
| `فيدبارسير_ينكودينجس_كسول_تشارديت_ينكودينج` | `feedparser.encodings.lazy_chardet_encoding` | دالة |
| `فيدبارسير_ينكودينجس_كونفيرت_إلى_وتف_8` | `feedparser.encodings.convert_to_utf8` | دالة |
| `فيدبارسير_USER_AGENT` | `feedparser.USER_AGENT` | ثابت |
| `فيدبارسير_ريسولف_ريلاتيف_URIS` | `feedparser.RESOLVE_RELATIVE_URIS` | ثابت |
| `فيدبارسير_سانيتيز_HTML` | `feedparser.SANITIZE_HTML` | ثابت |
| `فيدبارسير_هتب_اكسيبت_هيدير` | `feedparser.http.ACCEPT_HEADER` | ثابت |
| `فيدبارسير_ينكودينجس_ZERO_BYTES` | `feedparser.encodings.ZERO_BYTES` | ثابت |
| `فيدبارسير_ينكودينجس_وتف16ب_ماركير` | `feedparser.encodings.UTF16BE_MARKER` | ثابت |
| `فيدبارسير_ينكودينجس_وتف16ل_ماركير` | `feedparser.encodings.UTF16LE_MARKER` | ثابت |
| `فيدبارسير_ينكودينجس_وتف32ب_ماركير` | `feedparser.encodings.UTF32BE_MARKER` | ثابت |
| `فيدبارسير_ينكودينجس_وتف32ل_ماركير` | `feedparser.encodings.UTF32LE_MARKER` | ثابت |
| `فيدبارسير_ينكودينجس_يبكديك_ماركير` | `feedparser.encodings.EBCDIC_MARKER` | ثابت |
