"""مولّد تلقائياً — مكتبة modelcontextprotocol لـ APL.

مكتبة modelcontextprotocol للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية modelcontextprotocol، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MODELCONTEXTPROTOCOL_FUNCS = {
    "موديلكونتيكستبروتوكول_اناليتيكس_اناليتيكس": "modelcontextprotocol.analytics.Analytics",
    "موديلكونتيكستبروتوكول_اناليتيكس_اناليتيكس_تراك_يفينت": "modelcontextprotocol.analytics.Analytics.track_event",
    "موديلكونتيكستبروتوكول_اناليتيكس_اناليتيكس_يدينتيفي": "modelcontextprotocol.analytics.Analytics.identify",
    "موديلكونتيكستبروتوكول_باتيرنس_ديكوراتورس_ويث_إعادة_محاولة": "modelcontextprotocol.patterns.decorators.with_retry",
    "موديلكونتيكستبروتوكول_باتيرنس_ديكوراتورس_ويث_تسجيل": "modelcontextprotocol.patterns.decorators.with_logging",
    "موديلكونتيكستبروتوكول_ديبوجينج_تراسير_تراسير": "modelcontextprotocol.debugging.tracer.Tracer",
    "موديلكونتيكستبروتوكول_ديبوجينج_تراسير_تراسير_تراك_وبيراتيون": "modelcontextprotocol.debugging.tracer.Tracer.trace_operation",
    "موديلكونتيكستبروتوكول_ديبوجينج_تراسير_تراك_استدعاء": "modelcontextprotocol.debugging.tracer.trace_call",
    "موديلكونتيكستبروتوكول_ديبوجينج_لوجير_MCP_لوجير": "modelcontextprotocol.debugging.logger.MCPLogger",
    "موديلكونتيكستبروتوكول_ديبوجينج_لوجير_MCP_لوجير_خطأ": "modelcontextprotocol.debugging.logger.MCPLogger.error",
    "موديلكونتيكستبروتوكول_ديبوجينج_لوجير_MCP_لوجير_ديبوج": "modelcontextprotocol.debugging.logger.MCPLogger.debug",
    "موديلكونتيكستبروتوكول_ديبوجينج_لوجير_MCP_لوجير_كريتيكال": "modelcontextprotocol.debugging.logger.MCPLogger.critical",
    "موديلكونتيكستبروتوكول_ديبوجينج_لوجير_MCP_لوجير_معلومات": "modelcontextprotocol.debugging.logger.MCPLogger.info",
    "موديلكونتيكستبروتوكول_ديبوجينج_لوجير_MCP_لوجير_وارنينج": "modelcontextprotocol.debugging.logger.MCPLogger.warning",
    "موديلكونتيكستبروتوكول_ديبوجينج_لوجير_سيتوب_تسجيل": "modelcontextprotocol.debugging.logger.setup_logging",
    "موديلكونتيكستبروتوكول_ديبوجينج_ينسبيكتور_ميساج_ينسبيكتور": "modelcontextprotocol.debugging.inspector.message_inspector",
    "موديلكونتيكستبروتوكول_ديبوجينج_ينسبيكتور_ينسبيكتور": "modelcontextprotocol.debugging.inspector.Inspector",
    "موديلكونتيكستبروتوكول_ديبوجينج_ينسبيكتور_ينسبيكتور_ينسبيكت_تول_استدعاء": "modelcontextprotocol.debugging.inspector.Inspector.inspect_tool_call",
    "موديلكونتيكستبروتوكول_ديبوجينج_ينسبيكتور_ينسبيكتور_ينسبيكت_ميساج": "modelcontextprotocol.debugging.inspector.Inspector.inspect_message",
    "موديلكونتيكستبروتوكول_فاليداتيون_ستشيما_ستشيما_فاليداتور": "modelcontextprotocol.validation.schema.SchemaValidator",
    "موديلكونتيكستبروتوكول_فاليداتيون_ستشيما_ستشيما_فاليداتور_فاليدات_بيانات": "modelcontextprotocol.validation.schema.SchemaValidator.validate_data",
    "موديلكونتيكستبروتوكول_فاليداتيون_ستشيما_ستشيما_فاليداتور_فاليدات_تول_ستشيما": "modelcontextprotocol.validation.schema.SchemaValidator.validate_tool_schema",
    "موديلكونتيكستبروتوكول_فاليداتيون_ستشيما_فاليدات_تول_ستشيما": "modelcontextprotocol.validation.schema.validate_tool_schema",
    "موديلكونتيكستبروتوكول_فاليداتيون_ستشيما_فاليدات_ميساج": "modelcontextprotocol.validation.schema.validate_message",
    "موديلكونتيكستبروتوكول_فاليداتيون_ميساجيس_ميساج_فاليداتور": "modelcontextprotocol.validation.messages.MessageValidator",
    "موديلكونتيكستبروتوكول_فاليداتيون_ميساجيس_ميساج_فاليداتور_فاليدات_ريسبونس": "modelcontextprotocol.validation.messages.MessageValidator.validate_response",
    "موديلكونتيكستبروتوكول_فاليداتيون_ميساجيس_ميساج_فاليداتور_فاليدات_ريكويست": "modelcontextprotocol.validation.messages.MessageValidator.validate_request",
    "موديلكونتيكستبروتوكول_فاليداتيون_ميساجيس_ميساج_فاليداتور_فاليدات_نوتيفيكاتيون": "modelcontextprotocol.validation.messages.MessageValidator.validate_notification",
    "موديلكونتيكستبروتوكول_فاليداتيون_وري_URI_فاليداتور": "modelcontextprotocol.validation.uri.URIValidator",
    "موديلكونتيكستبروتوكول_فاليداتيون_وري_URI_فاليداتور_فاليدات_وري": "modelcontextprotocol.validation.uri.URIValidator.validate_uri",
    "موديلكونتيكستبروتوكول_فاليداتيون_وري_فاليدات_وري": "modelcontextprotocol.validation.uri.validate_uri",
    "موديلكونتيكستبروتوكول_موكس_سيرفير_موك_سيرفير": "modelcontextprotocol.mocks.server.MockServer",
    "موديلكونتيكستبروتوكول_موكس_سيرفير_موك_سيرفير_أضف_تول": "modelcontextprotocol.mocks.server.MockServer.add_tool",
    "موديلكونتيكستبروتوكول_موكس_سيرفير_موك_سيرفير_أضف_ريساورك": "modelcontextprotocol.mocks.server.MockServer.add_resource",
    "موديلكونتيكستبروتوكول_موكس_سيرفير_موك_سيرفير_استدعاء_تول": "modelcontextprotocol.mocks.server.MockServer.call_tool",
    "موديلكونتيكستبروتوكول_موكس_سيرفير_موك_سيرفير_اقرأ_ريساورك": "modelcontextprotocol.mocks.server.MockServer.read_resource",
    "موديلكونتيكستبروتوكول_موكس_سيرفير_موك_سيرفير_ريسيت": "modelcontextprotocol.mocks.server.MockServer.reset",
    "موديلكونتيكستبروتوكول_موكس_سيرفير_موك_سيرفير_فيريفي_تول_كاليد": "modelcontextprotocol.mocks.server.MockServer.verify_tool_called",
    "موديلكونتيكستبروتوكول_موكس_سيرفير_موك_سيرفير_فيريفي_ريساورك_اقرأ": "modelcontextprotocol.mocks.server.MockServer.verify_resource_read",
    "موديلكونتيكستبروتوكول_موكس_كلينت_موك_كلينت": "modelcontextprotocol.mocks.client.MockClient",
    "موديلكونتيكستبروتوكول_موكس_كلينت_موك_كلينت_ديسكونيكت": "modelcontextprotocol.mocks.client.MockClient.disconnect",
    "موديلكونتيكستبروتوكول_موكس_كلينت_موك_كلينت_ريسيت": "modelcontextprotocol.mocks.client.MockClient.reset",
    "موديلكونتيكستبروتوكول_موكس_كلينت_موك_كلينت_سيند_ريكويست": "modelcontextprotocol.mocks.client.MockClient.send_request",
    "موديلكونتيكستبروتوكول_موكس_كلينت_موك_كلينت_فيريفي_ريكويست": "modelcontextprotocol.mocks.client.MockClient.verify_request",
    "موديلكونتيكستبروتوكول_موكس_كلينت_موك_كلينت_كونيكت": "modelcontextprotocol.mocks.client.MockClient.connect",
}

MODELCONTEXTPROTOCOL_CONSTS = {
    "موديلكونتيكستبروتوكول_اناليتيكس_افتراضي_بوسثوج_HOST": "modelcontextprotocol.analytics.DEFAULT_POSTHOG_HOST",
    "موديلكونتيكستبروتوكول_اناليتيكس_افتراضي_بوسثوج_KEY": "modelcontextprotocol.analytics.DEFAULT_POSTHOG_KEY",
}

IMPORT_MODULES = ['modelcontextprotocol', 'modelcontextprotocol.analytics', 'modelcontextprotocol.debugging.inspector', 'modelcontextprotocol.debugging.logger', 'modelcontextprotocol.debugging.tracer', 'modelcontextprotocol.mocks.client', 'modelcontextprotocol.mocks.server', 'modelcontextprotocol.patterns.decorators', 'modelcontextprotocol.validation.messages', 'modelcontextprotocol.validation.schema', 'modelcontextprotocol.validation.uri']
IMPORT_CHECK = r"(?<![\w.])(?:modelcontextprotocol)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MODELCONTEXTPROTOCOL_HELP = [
    "# modelcontextprotocol - مكتبة modelcontextprotocol للغة APL",
]

_MODELCONTEXTPROTOCOL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _modelcontextprotocol_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MODELCONTEXTPROTOCOL_CONSTS:
        return MODELCONTEXTPROTOCOL_CONSTS[word]
    if word in MODELCONTEXTPROTOCOL_FUNCS:
        return MODELCONTEXTPROTOCOL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MODELCONTEXTPROTOCOL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MODELCONTEXTPROTOCOL_TOKEN.sub(_modelcontextprotocol_replace, text)
