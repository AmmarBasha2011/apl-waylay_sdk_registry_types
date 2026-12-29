Last updated: 2026-12-08

# مكتبة waylay_sdk_registry_types للغة APL

مكتبة waylay للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `waylay`.

## التثبيت

```
عمار مكتبة تحميل waylay_sdk_registry_types
```

أو من داخل مشروعك:

```apl
استورد waylay
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `waylay`، فلازم تكون متسطبة:

```
pip install waylay-sdk-registry-types
```

## الكلمات اللي بتضيفها

**122 عنصراً عربياً** (الدوال: 93، الثوابت: 29).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ويلي_سدك_إعداد_كلينت_ويث_إعداد` | `waylay.sdk.config.client.WithConfig` | دالة |
| `ويلي_سدك_إعداد_كلينت_ويث_إعداد_فروم_بروفيل` | `waylay.sdk.config.client.WithConfig.from_profile` | دالة |
| `ويلي_سدك_إعداد_كلينت_ويث_إعداد_فروم_توكين` | `waylay.sdk.config.client.WithConfig.from_token` | دالة |
| `ويلي_سدك_إعداد_كلينت_ويث_إعداد_فروم_كريدينتيالس` | `waylay.sdk.config.client.WithConfig.from_credentials` | دالة |
| `ويلي_سدك_إعداد_كلينت_ويث_إعداد_فروم_كلينت_كريدينتيالس` | `waylay.sdk.config.client.WithConfig.from_client_credentials` | دالة |
| `ويلي_سدك_إعداد_موديل_ويلي_إعداد` | `waylay.sdk.config.model.WaylayConfig` | دالة |
| `ويلي_سدك_إعداد_موديل_ويلي_إعداد_إعداد_ملف_مسار` | `waylay.sdk.config.model.WaylayConfig.config_file_path` | دالة |
| `ويلي_سدك_إعداد_موديل_ويلي_إعداد_إلى_قاموس` | `waylay.sdk.config.model.WaylayConfig.to_dict` | دالة |
| `ويلي_سدك_إعداد_موديل_ويلي_إعداد_احذف` | `waylay.sdk.config.model.WaylayConfig.delete` | دالة |
| `ويلي_سدك_إعداد_موديل_ويلي_إعداد_جلب_روت_ورل` | `waylay.sdk.config.model.WaylayConfig.get_root_url` | دالة |
| `ويلي_سدك_إعداد_موديل_ويلي_إعداد_جلب_سيتينجس` | `waylay.sdk.config.model.WaylayConfig.get_settings` | دالة |
| `ويلي_سدك_إعداد_موديل_ويلي_إعداد_جلب_فاليد_توكين` | `waylay.sdk.config.model.WaylayConfig.get_valid_token` | دالة |
| `ويلي_سدك_إعداد_موديل_ويلي_إعداد_حمّل` | `waylay.sdk.config.model.WaylayConfig.load` | دالة |
| `ويلي_سدك_إعداد_موديل_ويلي_إعداد_ساف` | `waylay.sdk.config.model.WaylayConfig.save` | دالة |
| `ويلي_سدك_إعداد_موديل_ويلي_إعداد_ضبط_روت_ورل` | `waylay.sdk.config.model.WaylayConfig.set_root_url` | دالة |
| `ويلي_سدك_إعداد_موديل_ويلي_إعداد_ضبط_لوكال_سيتينجس` | `waylay.sdk.config.model.WaylayConfig.set_local_settings` | دالة |
| `ويلي_سدك_إعداد_موديل_ويلي_إعداد_فروم_قاموس` | `waylay.sdk.config.model.WaylayConfig.from_dict` | دالة |
| `ويلي_سدك_إعداد_موديل_ويلي_إعداد_قائمة_بروفيليس` | `waylay.sdk.config.model.WaylayConfig.list_profiles` | دالة |
| `ويلي_سدك_ابي_سيرياليزاتيون_ريدابل` | `waylay.sdk.api.serialization.Readable` | دالة |
| `ويلي_سدك_ابي_سيرياليزاتيون_ريدابل_اقرأ` | `waylay.sdk.api.serialization.Readable.read` | دالة |
| `ويلي_سدك_ابي_سيرياليزاتيون_ويث_سيرياليزاتيون_سوبورت` | `waylay.sdk.api.serialization.WithSerializationSupport` | دالة |
| `ويلي_سدك_ابي_سيرياليزاتيون_ويث_سيرياليزاتيون_سوبورت_بويلد_ريكويست` | `waylay.sdk.api.serialization.WithSerializationSupport.build_request` | دالة |
| `ويلي_سدك_ابي_سيرياليزاتيون_ويث_سيرياليزاتيون_سوبورت_ديسيرياليز` | `waylay.sdk.api.serialization.WithSerializationSupport.deserialize` | دالة |
| `ويلي_سدك_ابي_سيرياليزاتيون_ويث_سيرياليزاتيون_سوبورت_ريكويست` | `waylay.sdk.api.serialization.WithSerializationSupport.request` | دالة |
| `ويلي_سدك_ابي_سيرياليزاتيون_ويث_سيرياليزاتيون_سوبورت_سيرياليز` | `waylay.sdk.api.serialization.WithSerializationSupport.serialize` | دالة |
| `ويلي_سدك_ابي_كلينت_ابي_كلينت` | `waylay.sdk.api.client.ApiClient` | دالة |
| `ويلي_سدك_ابي_كلينت_ابي_كلينت_اكلوس` | `waylay.sdk.api.client.ApiClient.aclose` | دالة |
| `ويلي_سدك_ابي_كلينت_ابي_كلينت_سيند` | `waylay.sdk.api.client.ApiClient.send` | دالة |
| `ويلي_سدك_ابي_كلينت_ابي_كلينت_ضبط_خيارات` | `waylay.sdk.api.client.ApiClient.set_options` | دالة |
| `ويلي_سدك_ابي_كلينت_ابي_كلينت_كلون` | `waylay.sdk.api.client.ApiClient.clone` | دالة |
| `ويلي_سدك_ابي_هتب_هتب_ريكويست_ارجومينتس` | `waylay.sdk.api.http.HttpRequestArguments` | دالة |
| `ويلي_سدك_ابي_هتب_هتب_كلينت_خيارات` | `waylay.sdk.api.http.HttpClientOptions` | دالة |
| `ويلي_سدك_ابي_يكسيبتيونس_ابي_خطأ` | `waylay.sdk.api.exceptions.ApiError` | دالة |
| `ويلي_سدك_ابي_يكسيبتيونس_ابي_خطأ_فروم_ريسبونس` | `waylay.sdk.api.exceptions.ApiError.from_response` | دالة |
| `ويلي_سدك_ابي_يكسيبتيونس_ابي_قيمة_خطأ` | `waylay.sdk.api.exceptions.ApiValueError` | دالة |
| `ويلي_سدك_ابي_يكسيبتيونس_تزامن_كتكس_مجت_نوت_سوبورتيد_خطأ` | `waylay.sdk.api.exceptions.SyncCtxMgtNotSupportedError` | دالة |
| `ويلي_سدك_ابي_يكسيبتيونس_ريندير_مسار` | `waylay.sdk.api.exceptions.render_path` | دالة |
| `ويلي_سدك_اوث_بارس_بارس_كريدينتيالس` | `waylay.sdk.auth.parse.parse_credentials` | دالة |
| `ويلي_سدك_اوث_بروفيدير_ويلي_توكين_اوث` | `waylay.sdk.auth.provider.WaylayTokenAuth` | دالة |
| `ويلي_سدك_اوث_بروفيدير_ويلي_توكين_اوث_اسور_فاليد_توكين` | `waylay.sdk.auth.provider.WaylayTokenAuth.assure_valid_token` | دالة |
| `ويلي_سدك_اوث_بروفيدير_ويلي_توكين_اوث_اسور_فاليد_توكين_اسينك` | `waylay.sdk.auth.provider.WaylayTokenAuth.assure_valid_token_async` | دالة |
| `ويلي_سدك_اوث_بروفيدير_ويلي_توكين_اوث_اسينك_اوث_فلو` | `waylay.sdk.auth.provider.WaylayTokenAuth.async_auth_flow` | دالة |
| `ويلي_سدك_اوث_بروفيدير_ويلي_توكين_اوث_تزامن_اوث_فلو` | `waylay.sdk.auth.provider.WaylayTokenAuth.sync_auth_flow` | دالة |
| `ويلي_سدك_اوث_موديل_ابليكاتيون_كريدينتيالس` | `waylay.sdk.auth.model.ApplicationCredentials` | دالة |
| `ويلي_سدك_اوث_موديل_ابليكاتيون_كريدينتيالس_إلى_قاموس` | `waylay.sdk.auth.model.ApplicationCredentials.to_dict` | دالة |
| `ويلي_سدك_اوث_موديل_توكين_كريدينتيالس` | `waylay.sdk.auth.model.TokenCredentials` | دالة |
| `ويلي_سدك_اوث_موديل_توكين_كريدينتيالس_إلى_قاموس` | `waylay.sdk.auth.model.TokenCredentials.to_dict` | دالة |
| `ويلي_سدك_اوث_موديل_توكين_كريدينتيالس_هل_ويل_فورميد` | `waylay.sdk.auth.model.TokenCredentials.is_well_formed` | دالة |
| `ويلي_سدك_اوث_موديل_كريدينتيالس_أساس` | `waylay.sdk.auth.model.CredentialsBase` | دالة |
| `ويلي_سدك_اوث_موديل_كريدينتيالس_نوع` | `waylay.sdk.auth.model.CredentialsType` | دالة |
| `ويلي_سدك_اوث_موديل_كلينت_كريدينتيالس` | `waylay.sdk.auth.model.ClientCredentials` | دالة |
| `ويلي_سدك_اوث_موديل_مفتاح_سيكريت_كريدينتيالس` | `waylay.sdk.auth.model.KeySecretCredentials` | دالة |
| `ويلي_سدك_اوث_موديل_مفتاح_سيكريت_كريدينتيالس_إلى_قاموس` | `waylay.sdk.auth.model.KeySecretCredentials.to_dict` | دالة |
| `ويلي_سدك_اوث_موديل_مفتاح_سيكريت_كريدينتيالس_إنشاء` | `waylay.sdk.auth.model.KeySecretCredentials.create` | دالة |
| `ويلي_سدك_اوث_موديل_مفتاح_سيكريت_كريدينتيالس_هل_ويل_فورميد` | `waylay.sdk.auth.model.KeySecretCredentials.is_well_formed` | دالة |
| `ويلي_سدك_اوث_موديل_نو_كريدينتيالس` | `waylay.sdk.auth.model.NoCredentials` | دالة |
| `ويلي_سدك_اوث_موديل_نو_كريدينتيالس_إلى_قاموس` | `waylay.sdk.auth.model.NoCredentials.to_dict` | دالة |
| `ويلي_سدك_اوث_موديل_نو_كريدينتيالس_هل_ويل_فورميد` | `waylay.sdk.auth.model.NoCredentials.is_well_formed` | دالة |
| `ويلي_سدك_اوث_موديل_ويلي_توكين` | `waylay.sdk.auth.model.WaylayToken` | دالة |
| `ويلي_سدك_اوث_موديل_ويلي_توكين_إلى_قاموس` | `waylay.sdk.auth.model.WaylayToken.to_dict` | دالة |
| `ويلي_سدك_اوث_موديل_ويلي_توكين_فاليدات` | `waylay.sdk.auth.model.WaylayToken.validate` | دالة |
| `ويلي_سدك_اوث_موديل_ويلي_كريدينتيالس` | `waylay.sdk.auth.model.WaylayCredentials` | دالة |
| `ويلي_سدك_اوث_موديل_ويلي_كريدينتيالس_إلى_قاموس` | `waylay.sdk.auth.model.WaylayCredentials.to_dict` | دالة |
| `ويلي_سدك_اوث_موديل_ويلي_كريدينتيالس_هل_ويل_فورميد` | `waylay.sdk.auth.model.WaylayCredentials.is_well_formed` | دالة |
| `ويلي_سدك_اوث_يكسيبتيونس_اوث_خطأ` | `waylay.sdk.auth.exceptions.AuthError` | دالة |
| `ويلي_سدك_اوث_يكسيبتيونس_توكين_بارس_خطأ` | `waylay.sdk.auth.exceptions.TokenParseError` | دالة |
| `ويلي_سدك_اوث_ينتيراكتيف_اسك` | `waylay.sdk.auth.interactive.ask` | دالة |
| `ويلي_سدك_اوث_ينتيراكتيف_اسك_جاتيوي` | `waylay.sdk.auth.interactive.ask_gateway` | دالة |
| `ويلي_سدك_اوث_ينتيراكتيف_اسك_سيكريت` | `waylay.sdk.auth.interactive.ask_secret` | دالة |
| `ويلي_سدك_اوث_ينتيراكتيف_اسك_يس_نو` | `waylay.sdk.auth.interactive.ask_yes_no` | دالة |
| `ويلي_سدك_اوث_ينتيراكتيف_تيل` | `waylay.sdk.auth.interactive.tell` | دالة |
| `ويلي_سدك_اوث_ينتيراكتيف_ريكويست_ستور_إعداد_ينتيراكتيف` | `waylay.sdk.auth.interactive.request_store_config_interactive` | دالة |
| `ويلي_سدك_اوث_ينتيراكتيف_ريكويست_كلينت_كريدينتيالس_ينتيراكتيف` | `waylay.sdk.auth.interactive.request_client_credentials_interactive` | دالة |
| `ويلي_سدك_اوث_ينتيراكتيف_ريكويست_ميجرات_إلى_جاتيوي_ينتيراكتيف` | `waylay.sdk.auth.interactive.request_migrate_to_gateway_interactive` | دالة |
| `ويلي_سدك_بلوجين_أساس_بلوجين_اكسيس` | `waylay.sdk.plugin.base.PluginAccess` | دالة |
| `ويلي_سدك_بلوجين_أساس_بلوجين_اكسيس_تكرار` | `waylay.sdk.plugin.base.PluginAccess.iter` | دالة |
| `ويلي_سدك_بلوجين_أساس_بلوجين_اكسيس_ريكوير` | `waylay.sdk.plugin.base.PluginAccess.require` | دالة |
| `ويلي_سدك_بلوجين_أساس_بلوجين_اكسيس_سيليكت` | `waylay.sdk.plugin.base.PluginAccess.select` | دالة |
| `ويلي_سدك_بلوجين_أساس_ويث_ابي_كلينت` | `waylay.sdk.plugin.base.WithApiClient` | دالة |
| `ويلي_سدك_بلوجين_أساس_ويلي_بلوجين` | `waylay.sdk.plugin.base.WaylayPlugin` | دالة |
| `ويلي_سدك_بلوجين_أساس_ويلي_تول` | `waylay.sdk.plugin.base.WaylayTool` | دالة |
| `ويلي_سدك_بلوجين_أساس_ويلي_سيرفيك` | `waylay.sdk.plugin.base.WaylayService` | دالة |
| `ويلي_سدك_بلوجين_كلينت_ويث_سيرفيسيس_اند_تولس` | `waylay.sdk.plugin.client.WithServicesAndTools` | دالة |
| `ويلي_سدك_بلوجين_كلينت_ويث_سيرفيسيس_اند_تولس_ريجيستير` | `waylay.sdk.plugin.client.WithServicesAndTools.register` | دالة |
| `ويلي_سدك_كلينت_ويلي_كلينت` | `waylay.sdk.client.WaylayClient` | دالة |
| `ويلي_سدك_يكسيبتيونس_إعداد_خطأ` | `waylay.sdk.exceptions.ConfigError` | دالة |
| `ويلي_سدك_يكسيبتيونس_ريست_خطأ` | `waylay.sdk.exceptions.RestError` | دالة |
| `ويلي_سدك_يكسيبتيونس_ريست_ريسبونس_بارس_خطأ` | `waylay.sdk.exceptions.RestResponseParseError` | دالة |
| `ويلي_سدك_يكسيبتيونس_ريست_ريسبونس_خطأ` | `waylay.sdk.exceptions.RestResponseError` | دالة |
| `ويلي_سدك_يكسيبتيونس_ريست_ريكويست_خطأ` | `waylay.sdk.exceptions.RestRequestError` | دالة |
| `ويلي_سدك_يكسيبتيونس_ريست_كونيكتيون_خطأ` | `waylay.sdk.exceptions.RestConnectionError` | دالة |
| `ويلي_سدك_يكسيبتيونس_ريكويست_خطأ` | `waylay.sdk.exceptions.RequestError` | دالة |
| `ويلي_سدك_يكسيبتيونس_ويلي_خطأ` | `waylay.sdk.exceptions.WaylayError` | دالة |
| `ويلي_سدك_إعداد_افتراضي_بروفيل` | `waylay.sdk.config.DEFAULT_PROFILE` | ثابت |
| `ويلي_سدك_إعداد_سيرفيك_KEY_اكاونتس` | `waylay.sdk.config.SERVICE_KEY_ACCOUNTS` | ثابت |
| `ويلي_سدك_إعداد_سيرفيك_KEY_جاتيوي` | `waylay.sdk.config.SERVICE_KEY_GATEWAY` | ثابت |
| `ويلي_سدك_إعداد_كلينت_افتراضي_بروفيل` | `waylay.sdk.config.client.DEFAULT_PROFILE` | ثابت |
| `ويلي_سدك_إعداد_كلينت_سيرفيك_KEY_اكاونتس` | `waylay.sdk.config.client.SERVICE_KEY_ACCOUNTS` | ثابت |
| `ويلي_سدك_إعداد_كلينت_سيرفيك_KEY_جاتيوي` | `waylay.sdk.config.client.SERVICE_KEY_GATEWAY` | ثابت |
| `ويلي_سدك_إعداد_موديل_DOC_URL_KEY` | `waylay.sdk.config.model.DOC_URL_KEY` | ثابت |
| `ويلي_سدك_إعداد_موديل_ابيدوك_URL_KEY` | `waylay.sdk.config.model.APIDOC_URL_KEY` | ثابت |
| `ويلي_سدك_إعداد_موديل_افتراضي_DOC_URL` | `waylay.sdk.config.model.DEFAULT_DOC_URL` | ثابت |
| `ويلي_سدك_إعداد_موديل_افتراضي_ابيدوك_URL` | `waylay.sdk.config.model.DEFAULT_APIDOC_URL` | ثابت |
| `ويلي_سدك_إعداد_موديل_افتراضي_بروفيل` | `waylay.sdk.config.model.DEFAULT_PROFILE` | ثابت |
| `ويلي_سدك_إعداد_موديل_افتراضي_جاتيوي_URL` | `waylay.sdk.config.model.DEFAULT_GATEWAY_URL` | ثابت |
| `ويلي_سدك_إعداد_موديل_سيرفيك_KEY_اكاونتس` | `waylay.sdk.config.model.SERVICE_KEY_ACCOUNTS` | ثابت |
| `ويلي_سدك_إعداد_موديل_سيرفيك_KEY_جاتيوي` | `waylay.sdk.config.model.SERVICE_KEY_GATEWAY` | ثابت |
| `ويلي_سدك_ابي_سيرياليزاتيون_TEXT_EVENT_تدفق_كونتينت_TYPE` | `waylay.sdk.api.serialization.TEXT_EVENT_STREAM_CONTENT_TYPE` | ثابت |
| `ويلي_سدك_ابي_سيرياليزاتيون_TYPE_تشيكينج` | `waylay.sdk.api.serialization.TYPE_CHECKING` | ثابت |
| `ويلي_سدك_ابي_سيرياليزاتيون_ندجسون_EVENT_تدفق_كونتينت_TYPE` | `waylay.sdk.api.serialization.NDJSON_EVENT_STREAM_CONTENT_TYPE` | ثابت |
| `ويلي_سدك_ابي_هتب_TYPE_تشيكينج` | `waylay.sdk.api.http.TYPE_CHECKING` | ثابت |
| `ويلي_سدك_ابي_يكسيبتيونس_TYPE_تشيكينج` | `waylay.sdk.api.exceptions.TYPE_CHECKING` | ثابت |
| `ويلي_سدك_اوث_موديل_كريدينتيالس_نوع_TOKEN` | `waylay.sdk.auth.model.CredentialsType.TOKEN` | ثابت |
| `ويلي_سدك_اوث_موديل_كريدينتيالس_نوع_ابليكاتيون` | `waylay.sdk.auth.model.CredentialsType.APPLICATION` | ثابت |
| `ويلي_سدك_اوث_موديل_كريدينتيالس_نوع_رد_نداء` | `waylay.sdk.auth.model.CredentialsType.CALLBACK` | ثابت |
| `ويلي_سدك_اوث_موديل_كريدينتيالس_نوع_كلينت` | `waylay.sdk.auth.model.CredentialsType.CLIENT` | ثابت |
| `ويلي_سدك_اوث_ينتيراكتيف_افتراضي_اكاونتس_URL` | `waylay.sdk.auth.interactive.DEFAULT_ACCOUNTS_URL` | ثابت |
| `ويلي_سدك_اوث_ينتيراكتيف_افتراضي_جاتيوي_URL` | `waylay.sdk.auth.interactive.DEFAULT_GATEWAY_URL` | ثابت |
| `ويلي_سدك_اوث_ينتيراكتيف_اكاونتس_USERS_ME_PATH` | `waylay.sdk.auth.interactive.ACCOUNTS_USERS_ME_PATH` | ثابت |
| `ويلي_سدك_بلوجين_نوع_ستوبس_TYPE_تشيكينج` | `waylay.sdk.plugin.type_stubs.TYPE_CHECKING` | ثابت |
| `ويلي_سدك_كلينت_TYPE_تشيكينج` | `waylay.sdk.client.TYPE_CHECKING` | ثابت |
| `ويلي_سدك_يكسيبتيونس_TYPE_تشيكينج` | `waylay.sdk.exceptions.TYPE_CHECKING` | ثابت |
