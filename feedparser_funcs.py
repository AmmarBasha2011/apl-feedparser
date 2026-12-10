"""مولّد تلقائياً — مكتبة feedparser لـ APL.

مكتبة feedparser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية feedparser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FEEDPARSER_FUNCS = {
    "فيدبارسير_ابي_بارس": "feedparser.api.parse",
    "فيدبارسير_ابي_صارم_فيد_بارسير": "feedparser.api.StrictFeedParser",
    "فيدبارسير_ابي_لوس_فيد_بارسير": "feedparser.api.LooseFeedParser",
    "فيدبارسير_داتيتيميس_ريجيستير_تاريخ_هاندلير": "feedparser.datetimes.registerDateHandler",
    "فيدبارسير_سانيتيزير_ريبلاك_دوكتيب": "feedparser.sanitizer.replace_doctype",
    "فيدبارسير_سجمل_نهاية_براكيت_طابق": "feedparser.sgml.EndBracketMatch",
    "فيدبارسير_سجمل_نهاية_براكيت_طابق_بدء": "feedparser.sgml.EndBracketMatch.start",
    "فيدبارسير_ناميسباسيس_ادمين_ناميسباك": "feedparser.namespaces.admin.Namespace",
    "فيدبارسير_ناميسباسيس_بسك_ناميسباك": "feedparser.namespaces.psc.Namespace",
    "فيدبارسير_ناميسباسيس_جيورس_ناميسباك": "feedparser.namespaces.georss.Namespace",
    "فيدبارسير_ناميسباسيس_دك_ناميسباك": "feedparser.namespaces.dc.Namespace",
    "فيدبارسير_ناميسباسيس_ك_ناميسباك": "feedparser.namespaces.cc.Namespace",
    "فيدبارسير_ناميسباسيس_ميديارس_ناميسباك": "feedparser.namespaces.mediarss.Namespace",
    "فيدبارسير_ناميسباسيس_يتونيس_ناميسباك": "feedparser.namespaces.itunes.Namespace",
    "فيدبارسير_هتب_جلب": "feedparser.http.get",
    "فيدبارسير_وتيل_فيد_بارسير_قاموس": "feedparser.util.FeedParserDict",
    "فيدبارسير_وتيل_فيد_بارسير_قاموس_جلب": "feedparser.util.FeedParserDict.get",
    "فيدبارسير_وتيل_فيد_بارسير_قاموس_ضبط_افتراضي": "feedparser.util.FeedParserDict.setdefault",
    "فيدبارسير_وتيل_فيد_بارسير_قاموس_يملك_مفتاح": "feedparser.util.FeedParserDict.has_key",
    "فيدبارسير_ورلس_ريسولف_ريلاتيف_وريس": "feedparser.urls.resolve_relative_uris",
    "فيدبارسير_ورلس_ريلاتيف_URI_ريسولفير": "feedparser.urls.RelativeURIResolver",
    "فيدبارسير_ورلس_ريلاتيف_URI_ريسولفير_ريسولف_وري": "feedparser.urls.RelativeURIResolver.resolve_uri",
    "فيدبارسير_ورلس_ريلاتيف_URI_ريسولفير_ونكنون_ستارتاج": "feedparser.urls.RelativeURIResolver.unknown_starttag",
    "فيدبارسير_ورلس_كونفيرت_إلى_يدن": "feedparser.urls.convert_to_idn",
    "فيدبارسير_ورلس_ماك_ساف_ابسولوت_وري": "feedparser.urls.make_safe_absolute_uri",
    "فيدبارسير_يكسيبتيونس_تشاراكتير_ينكودينج_وفيريد": "feedparser.exceptions.CharacterEncodingOverride",
    "فيدبارسير_يكسيبتيونس_تشاراكتير_ينكودينج_ونكنون": "feedparser.exceptions.CharacterEncodingUnknown",
    "فيدبارسير_يكسيبتيونس_ثينجس_نوبودي_كاريس_اباوت_بوت_مي": "feedparser.exceptions.ThingsNobodyCaresAboutButMe",
    "فيدبارسير_يكسيبتيونس_نون_XML_كونتينت_نوع": "feedparser.exceptions.NonXMLContentType",
    "فيدبارسير_يكسيبتيونس_ونديكلاريد_ناميسباك": "feedparser.exceptions.UndeclaredNamespace",
    "فيدبارسير_ينكودينجس_بارس_كونتينت_نوع": "feedparser.encodings.parse_content_type",
    "فيدبارسير_ينكودينجس_كسول_تشارديت_ينكودينج": "feedparser.encodings.lazy_chardet_encoding",
    "فيدبارسير_ينكودينجس_كونفيرت_إلى_وتف_8": "feedparser.encodings.convert_to_utf8",
}

FEEDPARSER_CONSTS = {
    "فيدبارسير_USER_AGENT": "feedparser.USER_AGENT",
    "فيدبارسير_ريسولف_ريلاتيف_URIS": "feedparser.RESOLVE_RELATIVE_URIS",
    "فيدبارسير_سانيتيز_HTML": "feedparser.SANITIZE_HTML",
    "فيدبارسير_هتب_اكسيبت_هيدير": "feedparser.http.ACCEPT_HEADER",
    "فيدبارسير_ينكودينجس_ZERO_BYTES": "feedparser.encodings.ZERO_BYTES",
    "فيدبارسير_ينكودينجس_وتف16ب_ماركير": "feedparser.encodings.UTF16BE_MARKER",
    "فيدبارسير_ينكودينجس_وتف16ل_ماركير": "feedparser.encodings.UTF16LE_MARKER",
    "فيدبارسير_ينكودينجس_وتف32ب_ماركير": "feedparser.encodings.UTF32BE_MARKER",
    "فيدبارسير_ينكودينجس_وتف32ل_ماركير": "feedparser.encodings.UTF32LE_MARKER",
    "فيدبارسير_ينكودينجس_يبكديك_ماركير": "feedparser.encodings.EBCDIC_MARKER",
}

IMPORT_MODULES = ['feedparser', 'feedparser.api', 'feedparser.datetimes', 'feedparser.encodings', 'feedparser.exceptions', 'feedparser.http', 'feedparser.namespaces.admin', 'feedparser.namespaces.cc', 'feedparser.namespaces.dc', 'feedparser.namespaces.georss', 'feedparser.namespaces.itunes', 'feedparser.namespaces.mediarss', 'feedparser.namespaces.psc', 'feedparser.sanitizer', 'feedparser.sgml', 'feedparser.urls', 'feedparser.util']
IMPORT_CHECK = r"(?<![\w.])(?:feedparser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FEEDPARSER_HELP = [
    "# feedparser - مكتبة feedparser للغة APL",
]

_FEEDPARSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _feedparser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FEEDPARSER_CONSTS:
        return FEEDPARSER_CONSTS[word]
    if word in FEEDPARSER_FUNCS:
        return FEEDPARSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FEEDPARSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FEEDPARSER_TOKEN.sub(_feedparser_replace, text)
