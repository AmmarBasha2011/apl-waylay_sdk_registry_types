"""مولّد تلقائياً — مكتبة waylay_sdk_registry_types لـ APL.

مكتبة waylay للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية waylay، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WAYLAY_SDK_REGISTRY_TYPES_FUNCS = {
    "ويلي_سدك_إعداد_كلينت_ويث_إعداد": "waylay.sdk.config.client.WithConfig",
    "ويلي_سدك_إعداد_كلينت_ويث_إعداد_فروم_بروفيل": "waylay.sdk.config.client.WithConfig.from_profile",
    "ويلي_سدك_إعداد_كلينت_ويث_إعداد_فروم_توكين": "waylay.sdk.config.client.WithConfig.from_token",
    "ويلي_سدك_إعداد_كلينت_ويث_إعداد_فروم_كريدينتيالس": "waylay.sdk.config.client.WithConfig.from_credentials",
    "ويلي_سدك_إعداد_كلينت_ويث_إعداد_فروم_كلينت_كريدينتيالس": "waylay.sdk.config.client.WithConfig.from_client_credentials",
    "ويلي_سدك_إعداد_موديل_ويلي_إعداد": "waylay.sdk.config.model.WaylayConfig",
    "ويلي_سدك_إعداد_موديل_ويلي_إعداد_إعداد_ملف_مسار": "waylay.sdk.config.model.WaylayConfig.config_file_path",
    "ويلي_سدك_إعداد_موديل_ويلي_إعداد_إلى_قاموس": "waylay.sdk.config.model.WaylayConfig.to_dict",
    "ويلي_سدك_إعداد_موديل_ويلي_إعداد_احذف": "waylay.sdk.config.model.WaylayConfig.delete",
    "ويلي_سدك_إعداد_موديل_ويلي_إعداد_جلب_روت_ورل": "waylay.sdk.config.model.WaylayConfig.get_root_url",
    "ويلي_سدك_إعداد_موديل_ويلي_إعداد_جلب_سيتينجس": "waylay.sdk.config.model.WaylayConfig.get_settings",
    "ويلي_سدك_إعداد_موديل_ويلي_إعداد_جلب_فاليد_توكين": "waylay.sdk.config.model.WaylayConfig.get_valid_token",
    "ويلي_سدك_إعداد_موديل_ويلي_إعداد_حمّل": "waylay.sdk.config.model.WaylayConfig.load",
    "ويلي_سدك_إعداد_موديل_ويلي_إعداد_ساف": "waylay.sdk.config.model.WaylayConfig.save",
    "ويلي_سدك_إعداد_موديل_ويلي_إعداد_ضبط_روت_ورل": "waylay.sdk.config.model.WaylayConfig.set_root_url",
    "ويلي_سدك_إعداد_موديل_ويلي_إعداد_ضبط_لوكال_سيتينجس": "waylay.sdk.config.model.WaylayConfig.set_local_settings",
    "ويلي_سدك_إعداد_موديل_ويلي_إعداد_فروم_قاموس": "waylay.sdk.config.model.WaylayConfig.from_dict",
    "ويلي_سدك_إعداد_موديل_ويلي_إعداد_قائمة_بروفيليس": "waylay.sdk.config.model.WaylayConfig.list_profiles",
    "ويلي_سدك_ابي_سيرياليزاتيون_ريدابل": "waylay.sdk.api.serialization.Readable",
    "ويلي_سدك_ابي_سيرياليزاتيون_ريدابل_اقرأ": "waylay.sdk.api.serialization.Readable.read",
    "ويلي_سدك_ابي_سيرياليزاتيون_ويث_سيرياليزاتيون_سوبورت": "waylay.sdk.api.serialization.WithSerializationSupport",
    "ويلي_سدك_ابي_سيرياليزاتيون_ويث_سيرياليزاتيون_سوبورت_بويلد_ريكويست": "waylay.sdk.api.serialization.WithSerializationSupport.build_request",
    "ويلي_سدك_ابي_سيرياليزاتيون_ويث_سيرياليزاتيون_سوبورت_ديسيرياليز": "waylay.sdk.api.serialization.WithSerializationSupport.deserialize",
    "ويلي_سدك_ابي_سيرياليزاتيون_ويث_سيرياليزاتيون_سوبورت_ريكويست": "waylay.sdk.api.serialization.WithSerializationSupport.request",
    "ويلي_سدك_ابي_سيرياليزاتيون_ويث_سيرياليزاتيون_سوبورت_سيرياليز": "waylay.sdk.api.serialization.WithSerializationSupport.serialize",
    "ويلي_سدك_ابي_كلينت_ابي_كلينت": "waylay.sdk.api.client.ApiClient",
    "ويلي_سدك_ابي_كلينت_ابي_كلينت_اكلوس": "waylay.sdk.api.client.ApiClient.aclose",
    "ويلي_سدك_ابي_كلينت_ابي_كلينت_سيند": "waylay.sdk.api.client.ApiClient.send",
    "ويلي_سدك_ابي_كلينت_ابي_كلينت_ضبط_خيارات": "waylay.sdk.api.client.ApiClient.set_options",
    "ويلي_سدك_ابي_كلينت_ابي_كلينت_كلون": "waylay.sdk.api.client.ApiClient.clone",
    "ويلي_سدك_ابي_هتب_هتب_ريكويست_ارجومينتس": "waylay.sdk.api.http.HttpRequestArguments",
    "ويلي_سدك_ابي_هتب_هتب_كلينت_خيارات": "waylay.sdk.api.http.HttpClientOptions",
    "ويلي_سدك_ابي_يكسيبتيونس_ابي_خطأ": "waylay.sdk.api.exceptions.ApiError",
    "ويلي_سدك_ابي_يكسيبتيونس_ابي_خطأ_فروم_ريسبونس": "waylay.sdk.api.exceptions.ApiError.from_response",
    "ويلي_سدك_ابي_يكسيبتيونس_ابي_قيمة_خطأ": "waylay.sdk.api.exceptions.ApiValueError",
    "ويلي_سدك_ابي_يكسيبتيونس_تزامن_كتكس_مجت_نوت_سوبورتيد_خطأ": "waylay.sdk.api.exceptions.SyncCtxMgtNotSupportedError",
    "ويلي_سدك_ابي_يكسيبتيونس_ريندير_مسار": "waylay.sdk.api.exceptions.render_path",
    "ويلي_سدك_اوث_بارس_بارس_كريدينتيالس": "waylay.sdk.auth.parse.parse_credentials",
    "ويلي_سدك_اوث_بروفيدير_ويلي_توكين_اوث": "waylay.sdk.auth.provider.WaylayTokenAuth",
    "ويلي_سدك_اوث_بروفيدير_ويلي_توكين_اوث_اسور_فاليد_توكين": "waylay.sdk.auth.provider.WaylayTokenAuth.assure_valid_token",
    "ويلي_سدك_اوث_بروفيدير_ويلي_توكين_اوث_اسور_فاليد_توكين_اسينك": "waylay.sdk.auth.provider.WaylayTokenAuth.assure_valid_token_async",
    "ويلي_سدك_اوث_بروفيدير_ويلي_توكين_اوث_اسينك_اوث_فلو": "waylay.sdk.auth.provider.WaylayTokenAuth.async_auth_flow",
    "ويلي_سدك_اوث_بروفيدير_ويلي_توكين_اوث_تزامن_اوث_فلو": "waylay.sdk.auth.provider.WaylayTokenAuth.sync_auth_flow",
    "ويلي_سدك_اوث_موديل_ابليكاتيون_كريدينتيالس": "waylay.sdk.auth.model.ApplicationCredentials",
    "ويلي_سدك_اوث_موديل_ابليكاتيون_كريدينتيالس_إلى_قاموس": "waylay.sdk.auth.model.ApplicationCredentials.to_dict",
    "ويلي_سدك_اوث_موديل_توكين_كريدينتيالس": "waylay.sdk.auth.model.TokenCredentials",
    "ويلي_سدك_اوث_موديل_توكين_كريدينتيالس_إلى_قاموس": "waylay.sdk.auth.model.TokenCredentials.to_dict",
    "ويلي_سدك_اوث_موديل_توكين_كريدينتيالس_هل_ويل_فورميد": "waylay.sdk.auth.model.TokenCredentials.is_well_formed",
    "ويلي_سدك_اوث_موديل_كريدينتيالس_أساس": "waylay.sdk.auth.model.CredentialsBase",
    "ويلي_سدك_اوث_موديل_كريدينتيالس_نوع": "waylay.sdk.auth.model.CredentialsType",
    "ويلي_سدك_اوث_موديل_كلينت_كريدينتيالس": "waylay.sdk.auth.model.ClientCredentials",
    "ويلي_سدك_اوث_موديل_مفتاح_سيكريت_كريدينتيالس": "waylay.sdk.auth.model.KeySecretCredentials",
    "ويلي_سدك_اوث_موديل_مفتاح_سيكريت_كريدينتيالس_إلى_قاموس": "waylay.sdk.auth.model.KeySecretCredentials.to_dict",
    "ويلي_سدك_اوث_موديل_مفتاح_سيكريت_كريدينتيالس_إنشاء": "waylay.sdk.auth.model.KeySecretCredentials.create",
    "ويلي_سدك_اوث_موديل_مفتاح_سيكريت_كريدينتيالس_هل_ويل_فورميد": "waylay.sdk.auth.model.KeySecretCredentials.is_well_formed",
    "ويلي_سدك_اوث_موديل_نو_كريدينتيالس": "waylay.sdk.auth.model.NoCredentials",
    "ويلي_سدك_اوث_موديل_نو_كريدينتيالس_إلى_قاموس": "waylay.sdk.auth.model.NoCredentials.to_dict",
    "ويلي_سدك_اوث_موديل_نو_كريدينتيالس_هل_ويل_فورميد": "waylay.sdk.auth.model.NoCredentials.is_well_formed",
    "ويلي_سدك_اوث_موديل_ويلي_توكين": "waylay.sdk.auth.model.WaylayToken",
    "ويلي_سدك_اوث_موديل_ويلي_توكين_إلى_قاموس": "waylay.sdk.auth.model.WaylayToken.to_dict",
    "ويلي_سدك_اوث_موديل_ويلي_توكين_فاليدات": "waylay.sdk.auth.model.WaylayToken.validate",
    "ويلي_سدك_اوث_موديل_ويلي_كريدينتيالس": "waylay.sdk.auth.model.WaylayCredentials",
    "ويلي_سدك_اوث_موديل_ويلي_كريدينتيالس_إلى_قاموس": "waylay.sdk.auth.model.WaylayCredentials.to_dict",
    "ويلي_سدك_اوث_موديل_ويلي_كريدينتيالس_هل_ويل_فورميد": "waylay.sdk.auth.model.WaylayCredentials.is_well_formed",
    "ويلي_سدك_اوث_يكسيبتيونس_اوث_خطأ": "waylay.sdk.auth.exceptions.AuthError",
    "ويلي_سدك_اوث_يكسيبتيونس_توكين_بارس_خطأ": "waylay.sdk.auth.exceptions.TokenParseError",
    "ويلي_سدك_اوث_ينتيراكتيف_اسك": "waylay.sdk.auth.interactive.ask",
    "ويلي_سدك_اوث_ينتيراكتيف_اسك_جاتيوي": "waylay.sdk.auth.interactive.ask_gateway",
    "ويلي_سدك_اوث_ينتيراكتيف_اسك_سيكريت": "waylay.sdk.auth.interactive.ask_secret",
    "ويلي_سدك_اوث_ينتيراكتيف_اسك_يس_نو": "waylay.sdk.auth.interactive.ask_yes_no",
    "ويلي_سدك_اوث_ينتيراكتيف_تيل": "waylay.sdk.auth.interactive.tell",
    "ويلي_سدك_اوث_ينتيراكتيف_ريكويست_ستور_إعداد_ينتيراكتيف": "waylay.sdk.auth.interactive.request_store_config_interactive",
    "ويلي_سدك_اوث_ينتيراكتيف_ريكويست_كلينت_كريدينتيالس_ينتيراكتيف": "waylay.sdk.auth.interactive.request_client_credentials_interactive",
    "ويلي_سدك_اوث_ينتيراكتيف_ريكويست_ميجرات_إلى_جاتيوي_ينتيراكتيف": "waylay.sdk.auth.interactive.request_migrate_to_gateway_interactive",
    "ويلي_سدك_بلوجين_أساس_بلوجين_اكسيس": "waylay.sdk.plugin.base.PluginAccess",
    "ويلي_سدك_بلوجين_أساس_بلوجين_اكسيس_تكرار": "waylay.sdk.plugin.base.PluginAccess.iter",
    "ويلي_سدك_بلوجين_أساس_بلوجين_اكسيس_ريكوير": "waylay.sdk.plugin.base.PluginAccess.require",
    "ويلي_سدك_بلوجين_أساس_بلوجين_اكسيس_سيليكت": "waylay.sdk.plugin.base.PluginAccess.select",
    "ويلي_سدك_بلوجين_أساس_ويث_ابي_كلينت": "waylay.sdk.plugin.base.WithApiClient",
    "ويلي_سدك_بلوجين_أساس_ويلي_بلوجين": "waylay.sdk.plugin.base.WaylayPlugin",
    "ويلي_سدك_بلوجين_أساس_ويلي_تول": "waylay.sdk.plugin.base.WaylayTool",
    "ويلي_سدك_بلوجين_أساس_ويلي_سيرفيك": "waylay.sdk.plugin.base.WaylayService",
    "ويلي_سدك_بلوجين_كلينت_ويث_سيرفيسيس_اند_تولس": "waylay.sdk.plugin.client.WithServicesAndTools",
    "ويلي_سدك_بلوجين_كلينت_ويث_سيرفيسيس_اند_تولس_ريجيستير": "waylay.sdk.plugin.client.WithServicesAndTools.register",
    "ويلي_سدك_كلينت_ويلي_كلينت": "waylay.sdk.client.WaylayClient",
    "ويلي_سدك_يكسيبتيونس_إعداد_خطأ": "waylay.sdk.exceptions.ConfigError",
    "ويلي_سدك_يكسيبتيونس_ريست_خطأ": "waylay.sdk.exceptions.RestError",
    "ويلي_سدك_يكسيبتيونس_ريست_ريسبونس_بارس_خطأ": "waylay.sdk.exceptions.RestResponseParseError",
    "ويلي_سدك_يكسيبتيونس_ريست_ريسبونس_خطأ": "waylay.sdk.exceptions.RestResponseError",
    "ويلي_سدك_يكسيبتيونس_ريست_ريكويست_خطأ": "waylay.sdk.exceptions.RestRequestError",
    "ويلي_سدك_يكسيبتيونس_ريست_كونيكتيون_خطأ": "waylay.sdk.exceptions.RestConnectionError",
    "ويلي_سدك_يكسيبتيونس_ريكويست_خطأ": "waylay.sdk.exceptions.RequestError",
    "ويلي_سدك_يكسيبتيونس_ويلي_خطأ": "waylay.sdk.exceptions.WaylayError",
}

WAYLAY_SDK_REGISTRY_TYPES_CONSTS = {
    "ويلي_سدك_إعداد_افتراضي_بروفيل": "waylay.sdk.config.DEFAULT_PROFILE",
    "ويلي_سدك_إعداد_سيرفيك_KEY_اكاونتس": "waylay.sdk.config.SERVICE_KEY_ACCOUNTS",
    "ويلي_سدك_إعداد_سيرفيك_KEY_جاتيوي": "waylay.sdk.config.SERVICE_KEY_GATEWAY",
    "ويلي_سدك_إعداد_كلينت_افتراضي_بروفيل": "waylay.sdk.config.client.DEFAULT_PROFILE",
    "ويلي_سدك_إعداد_كلينت_سيرفيك_KEY_اكاونتس": "waylay.sdk.config.client.SERVICE_KEY_ACCOUNTS",
    "ويلي_سدك_إعداد_كلينت_سيرفيك_KEY_جاتيوي": "waylay.sdk.config.client.SERVICE_KEY_GATEWAY",
    "ويلي_سدك_إعداد_موديل_DOC_URL_KEY": "waylay.sdk.config.model.DOC_URL_KEY",
    "ويلي_سدك_إعداد_موديل_ابيدوك_URL_KEY": "waylay.sdk.config.model.APIDOC_URL_KEY",
    "ويلي_سدك_إعداد_موديل_افتراضي_DOC_URL": "waylay.sdk.config.model.DEFAULT_DOC_URL",
    "ويلي_سدك_إعداد_موديل_افتراضي_ابيدوك_URL": "waylay.sdk.config.model.DEFAULT_APIDOC_URL",
    "ويلي_سدك_إعداد_موديل_افتراضي_بروفيل": "waylay.sdk.config.model.DEFAULT_PROFILE",
    "ويلي_سدك_إعداد_موديل_افتراضي_جاتيوي_URL": "waylay.sdk.config.model.DEFAULT_GATEWAY_URL",
    "ويلي_سدك_إعداد_موديل_سيرفيك_KEY_اكاونتس": "waylay.sdk.config.model.SERVICE_KEY_ACCOUNTS",
    "ويلي_سدك_إعداد_موديل_سيرفيك_KEY_جاتيوي": "waylay.sdk.config.model.SERVICE_KEY_GATEWAY",
    "ويلي_سدك_ابي_سيرياليزاتيون_TEXT_EVENT_تدفق_كونتينت_TYPE": "waylay.sdk.api.serialization.TEXT_EVENT_STREAM_CONTENT_TYPE",
    "ويلي_سدك_ابي_سيرياليزاتيون_TYPE_تشيكينج": "waylay.sdk.api.serialization.TYPE_CHECKING",
    "ويلي_سدك_ابي_سيرياليزاتيون_ندجسون_EVENT_تدفق_كونتينت_TYPE": "waylay.sdk.api.serialization.NDJSON_EVENT_STREAM_CONTENT_TYPE",
    "ويلي_سدك_ابي_هتب_TYPE_تشيكينج": "waylay.sdk.api.http.TYPE_CHECKING",
    "ويلي_سدك_ابي_يكسيبتيونس_TYPE_تشيكينج": "waylay.sdk.api.exceptions.TYPE_CHECKING",
    "ويلي_سدك_اوث_موديل_كريدينتيالس_نوع_TOKEN": "waylay.sdk.auth.model.CredentialsType.TOKEN",
    "ويلي_سدك_اوث_موديل_كريدينتيالس_نوع_ابليكاتيون": "waylay.sdk.auth.model.CredentialsType.APPLICATION",
    "ويلي_سدك_اوث_موديل_كريدينتيالس_نوع_رد_نداء": "waylay.sdk.auth.model.CredentialsType.CALLBACK",
    "ويلي_سدك_اوث_موديل_كريدينتيالس_نوع_كلينت": "waylay.sdk.auth.model.CredentialsType.CLIENT",
    "ويلي_سدك_اوث_ينتيراكتيف_افتراضي_اكاونتس_URL": "waylay.sdk.auth.interactive.DEFAULT_ACCOUNTS_URL",
    "ويلي_سدك_اوث_ينتيراكتيف_افتراضي_جاتيوي_URL": "waylay.sdk.auth.interactive.DEFAULT_GATEWAY_URL",
    "ويلي_سدك_اوث_ينتيراكتيف_اكاونتس_USERS_ME_PATH": "waylay.sdk.auth.interactive.ACCOUNTS_USERS_ME_PATH",
    "ويلي_سدك_بلوجين_نوع_ستوبس_TYPE_تشيكينج": "waylay.sdk.plugin.type_stubs.TYPE_CHECKING",
    "ويلي_سدك_كلينت_TYPE_تشيكينج": "waylay.sdk.client.TYPE_CHECKING",
    "ويلي_سدك_يكسيبتيونس_TYPE_تشيكينج": "waylay.sdk.exceptions.TYPE_CHECKING",
}

IMPORT_MODULES = ['waylay', 'waylay.sdk.api.client', 'waylay.sdk.api.exceptions', 'waylay.sdk.api.http', 'waylay.sdk.api.serialization', 'waylay.sdk.auth.exceptions', 'waylay.sdk.auth.interactive', 'waylay.sdk.auth.model', 'waylay.sdk.auth.parse', 'waylay.sdk.auth.provider', 'waylay.sdk.client', 'waylay.sdk.config', 'waylay.sdk.config.client', 'waylay.sdk.config.model', 'waylay.sdk.exceptions', 'waylay.sdk.plugin.base', 'waylay.sdk.plugin.client', 'waylay.sdk.plugin.type_stubs']
IMPORT_CHECK = r"(?<![\w.])(?:waylay)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WAYLAY_SDK_REGISTRY_TYPES_HELP = [
    "# waylay_sdk_registry_types - مكتبة waylay للغة APL",
]

_WAYLAY_SDK_REGISTRY_TYPES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _waylay_sdk_registry_types_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WAYLAY_SDK_REGISTRY_TYPES_CONSTS:
        return WAYLAY_SDK_REGISTRY_TYPES_CONSTS[word]
    if word in WAYLAY_SDK_REGISTRY_TYPES_FUNCS:
        return WAYLAY_SDK_REGISTRY_TYPES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WAYLAY_SDK_REGISTRY_TYPES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WAYLAY_SDK_REGISTRY_TYPES_TOKEN.sub(_waylay_sdk_registry_types_replace, text)
