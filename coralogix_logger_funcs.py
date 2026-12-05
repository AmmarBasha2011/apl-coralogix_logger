"""مولّد تلقائياً — مكتبة coralogix_logger لـ APL.

مكتبة coralogix للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية coralogix، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CORALOGIX_LOGGER_FUNCS = {
    "كورالوجيكس_كونستانتس_كورالوجيكس": "coralogix.constants.Coralogix",
    "كورالوجيكس_كونستانتس_كورالوجيكس_جلب_سجل_ورل": "coralogix.constants.Coralogix.get_log_url",
    "كورالوجيكس_كونستانتس_كورالوجيكس_جلب_وقت_فرق_ورل": "coralogix.constants.Coralogix.get_time_delta_url",
    "كورالوجيكس_كونستانتس_كورالوجيكس_طبّق_سيفيريتي": "coralogix.constants.Coralogix.map_severity",
    "كورالوجيكس_ماناجير_لوجير_ماناجير": "coralogix.manager.LoggerManager",
    "كورالوجيكس_ماناجير_لوجير_ماناجير_أضف_لوجلين": "coralogix.manager.LoggerManager.add_logline",
    "كورالوجيكس_ماناجير_لوجير_ماناجير_إيقاف": "coralogix.manager.LoggerManager.stop",
    "كورالوجيكس_ماناجير_لوجير_ماناجير_حدّث_وقت_فرق_ينتيرفال": "coralogix.manager.LoggerManager.update_time_delta_interval",
    "كورالوجيكس_ماناجير_لوجير_ماناجير_سيند_ينيت_ميساج": "coralogix.manager.LoggerManager.send_init_message",
    "كورالوجيكس_ماناجير_لوجير_ماناجير_فلوش": "coralogix.manager.LoggerManager.flush",
    "كورالوجيكس_ماناجير_لوجير_ماناجير_كونفيجور": "coralogix.manager.LoggerManager.configure",
    "كورالوجيكس_ماناجير_لوجير_ماناجير_ينيتياليز": "coralogix.manager.LoggerManager.initialize",
    "كورالوجيكس_ماناجير_هاندلير": "coralogix.manager.handler",
    "كورالوجيكس_هاندليرس_ديبوج_ديبوج_لوجير": "coralogix.handlers.debug.DebugLogger",
    "كورالوجيكس_هاندليرس_ديبوج_ديبوج_لوجير_استثناء": "coralogix.handlers.debug.DebugLogger.exception",
    "كورالوجيكس_هاندليرس_ديبوج_ديبوج_لوجير_خطأ": "coralogix.handlers.debug.DebugLogger.error",
    "كورالوجيكس_هاندليرس_ديبوج_ديبوج_لوجير_ديبوج": "coralogix.handlers.debug.DebugLogger.debug",
    "كورالوجيكس_هاندليرس_ديبوج_ديبوج_لوجير_سجل": "coralogix.handlers.debug.DebugLogger.log",
    "كورالوجيكس_هاندليرس_ديبوج_ديبوج_لوجير_معلومات": "coralogix.handlers.debug.DebugLogger.info",
    "كورالوجيكس_هاندليرس_ديبوج_ديبوج_لوجير_وارنينج": "coralogix.handlers.debug.DebugLogger.warning",
    "كورالوجيكس_هاندليرس_كورالوجيكس_كورالوجيكس_لوجير": "coralogix.handlers.coralogix.CoralogixLogger",
    "كورالوجيكس_هاندليرس_كورالوجيكس_كورالوجيكس_لوجير_جلب_لوجير": "coralogix.handlers.coralogix.CoralogixLogger.get_logger",
    "كورالوجيكس_هاندليرس_كورالوجيكس_كورالوجيكس_لوجير_سجل": "coralogix.handlers.coralogix.CoralogixLogger.log",
    "كورالوجيكس_هاندليرس_كورالوجيكس_كورالوجيكس_لوجير_ضبط_ديبوج_نمط": "coralogix.handlers.coralogix.CoralogixLogger.set_debug_mode",
    "كورالوجيكس_هاندليرس_كورالوجيكس_كورالوجيكس_لوجير_فلوش_ميساجيس": "coralogix.handlers.coralogix.CoralogixLogger.flush_messages",
    "كورالوجيكس_هاندليرس_كورالوجيكس_كورالوجيكس_لوجير_كونفيجور": "coralogix.handlers.coralogix.CoralogixLogger.configure",
    "كورالوجيكس_هاندليرس_كورالوجيكس_كورالوجيكس_لوجير_يميت": "coralogix.handlers.coralogix.CoralogixLogger.emit",
    "كورالوجيكس_هتب_كورالوجيكس_HTTP_سيندير": "coralogix.http.CoralogixHTTPSender",
    "كورالوجيكس_هتب_كورالوجيكس_HTTP_سيندير_جلب_وقت_تزامن": "coralogix.http.CoralogixHTTPSender.get_time_sync",
    "كورالوجيكس_هتب_كورالوجيكس_HTTP_سيندير_سيند_ريكويست": "coralogix.http.CoralogixHTTPSender.send_request",
}

CORALOGIX_LOGGER_CONSTS = {
    "كورالوجيكس_كونستانتس_كورالوجيكس_FAST_SEND_SPEED_ينتيرفال": "coralogix.constants.Coralogix.FAST_SEND_SPEED_INTERVAL",
    "كورالوجيكس_كونستانتس_كورالوجيكس_HTTP_SEND_RETRY_COUNT": "coralogix.constants.Coralogix.HTTP_SEND_RETRY_COUNT",
    "كورالوجيكس_كونستانتس_كورالوجيكس_HTTP_SEND_RETRY_ينتيرفال": "coralogix.constants.Coralogix.HTTP_SEND_RETRY_INTERVAL",
    "كورالوجيكس_كونستانتس_كورالوجيكس_HTTP_مهلة": "coralogix.constants.Coralogix.HTTP_TIMEOUT",
    "كورالوجيكس_كونستانتس_كورالوجيكس_LOG_FILE_NAME": "coralogix.constants.Coralogix.LOG_FILE_NAME",
    "كورالوجيكس_كونستانتس_كورالوجيكس_MAX_LOG_CHUNK_SIZE": "coralogix.constants.Coralogix.MAX_LOG_CHUNK_SIZE",
    "كورالوجيكس_كونستانتس_كورالوجيكس_MAX_LOG_بوفير_SIZE": "coralogix.constants.Coralogix.MAX_LOG_BUFFER_SIZE",
    "كورالوجيكس_كونستانتس_كورالوجيكس_NO_APP_NAME": "coralogix.constants.Coralogix.NO_APP_NAME",
    "كورالوجيكس_كونستانتس_كورالوجيكس_NO_SUB_سيستيم": "coralogix.constants.Coralogix.NO_SUB_SYSTEM",
    "كورالوجيكس_كونستانتس_كورالوجيكس_SYNC_TIME_حدّث_ينتيرفال": "coralogix.constants.Coralogix.SYNC_TIME_UPDATE_INTERVAL",
    "كورالوجيكس_كونستانتس_كورالوجيكس_TIME_DELAY_مهلة": "coralogix.constants.Coralogix.TIME_DELAY_TIMEOUT",
    "كورالوجيكس_كونستانتس_كورالوجيكس_فيليد_بريفات_KEY": "coralogix.constants.Coralogix.FAILED_PRIVATE_KEY",
    "كورالوجيكس_كونستانتس_كورالوجيكس_كورالوجيكس_LOG_URL": "coralogix.constants.Coralogix.CORALOGIX_LOG_URL",
    "كورالوجيكس_كونستانتس_كورالوجيكس_كورالوجيكس_TIME_DELTA_URL": "coralogix.constants.Coralogix.CORALOGIX_TIME_DELTA_URL",
    "كورالوجيكس_كونستانتس_كورالوجيكس_كورالوجيكس_كاتيجوري": "coralogix.constants.Coralogix.CORALOGIX_CATEGORY",
    "كورالوجيكس_كونستانتس_كورالوجيكس_نورمال_SEND_SPEED_ينتيرفال": "coralogix.constants.Coralogix.NORMAL_SEND_SPEED_INTERVAL",
}

IMPORT_MODULES = ['coralogix', 'coralogix.constants', 'coralogix.handlers.coralogix', 'coralogix.handlers.debug', 'coralogix.http', 'coralogix.manager']
IMPORT_CHECK = r"(?<![\w.])(?:coralogix)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CORALOGIX_LOGGER_HELP = [
    "# coralogix_logger - مكتبة coralogix للغة APL",
]

_CORALOGIX_LOGGER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _coralogix_logger_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CORALOGIX_LOGGER_CONSTS:
        return CORALOGIX_LOGGER_CONSTS[word]
    if word in CORALOGIX_LOGGER_FUNCS:
        return CORALOGIX_LOGGER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CORALOGIX_LOGGER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CORALOGIX_LOGGER_TOKEN.sub(_coralogix_logger_replace, text)
