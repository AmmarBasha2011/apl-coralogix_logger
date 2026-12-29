Last updated: 2026-12-05

# مكتبة coralogix_logger للغة APL

مكتبة coralogix للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `coralogix`.

## التثبيت

```
عمار مكتبة تحميل coralogix_logger
```

أو من داخل مشروعك:

```apl
استورد coralogix
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `coralogix`، فلازم تكون متسطبة:

```
pip install coralogix_logger
```

## الكلمات اللي بتضيفها

**46 عنصراً عربياً** (الدوال: 30، الثوابت: 16).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كورالوجيكس_كونستانتس_كورالوجيكس` | `coralogix.constants.Coralogix` | دالة |
| `كورالوجيكس_كونستانتس_كورالوجيكس_جلب_سجل_ورل` | `coralogix.constants.Coralogix.get_log_url` | دالة |
| `كورالوجيكس_كونستانتس_كورالوجيكس_جلب_وقت_فرق_ورل` | `coralogix.constants.Coralogix.get_time_delta_url` | دالة |
| `كورالوجيكس_كونستانتس_كورالوجيكس_طبّق_سيفيريتي` | `coralogix.constants.Coralogix.map_severity` | دالة |
| `كورالوجيكس_ماناجير_لوجير_ماناجير` | `coralogix.manager.LoggerManager` | دالة |
| `كورالوجيكس_ماناجير_لوجير_ماناجير_أضف_لوجلين` | `coralogix.manager.LoggerManager.add_logline` | دالة |
| `كورالوجيكس_ماناجير_لوجير_ماناجير_إيقاف` | `coralogix.manager.LoggerManager.stop` | دالة |
| `كورالوجيكس_ماناجير_لوجير_ماناجير_حدّث_وقت_فرق_ينتيرفال` | `coralogix.manager.LoggerManager.update_time_delta_interval` | دالة |
| `كورالوجيكس_ماناجير_لوجير_ماناجير_سيند_ينيت_ميساج` | `coralogix.manager.LoggerManager.send_init_message` | دالة |
| `كورالوجيكس_ماناجير_لوجير_ماناجير_فلوش` | `coralogix.manager.LoggerManager.flush` | دالة |
| `كورالوجيكس_ماناجير_لوجير_ماناجير_كونفيجور` | `coralogix.manager.LoggerManager.configure` | دالة |
| `كورالوجيكس_ماناجير_لوجير_ماناجير_ينيتياليز` | `coralogix.manager.LoggerManager.initialize` | دالة |
| `كورالوجيكس_ماناجير_هاندلير` | `coralogix.manager.handler` | دالة |
| `كورالوجيكس_هاندليرس_ديبوج_ديبوج_لوجير` | `coralogix.handlers.debug.DebugLogger` | دالة |
| `كورالوجيكس_هاندليرس_ديبوج_ديبوج_لوجير_استثناء` | `coralogix.handlers.debug.DebugLogger.exception` | دالة |
| `كورالوجيكس_هاندليرس_ديبوج_ديبوج_لوجير_خطأ` | `coralogix.handlers.debug.DebugLogger.error` | دالة |
| `كورالوجيكس_هاندليرس_ديبوج_ديبوج_لوجير_ديبوج` | `coralogix.handlers.debug.DebugLogger.debug` | دالة |
| `كورالوجيكس_هاندليرس_ديبوج_ديبوج_لوجير_سجل` | `coralogix.handlers.debug.DebugLogger.log` | دالة |
| `كورالوجيكس_هاندليرس_ديبوج_ديبوج_لوجير_معلومات` | `coralogix.handlers.debug.DebugLogger.info` | دالة |
| `كورالوجيكس_هاندليرس_ديبوج_ديبوج_لوجير_وارنينج` | `coralogix.handlers.debug.DebugLogger.warning` | دالة |
| `كورالوجيكس_هاندليرس_كورالوجيكس_كورالوجيكس_لوجير` | `coralogix.handlers.coralogix.CoralogixLogger` | دالة |
| `كورالوجيكس_هاندليرس_كورالوجيكس_كورالوجيكس_لوجير_جلب_لوجير` | `coralogix.handlers.coralogix.CoralogixLogger.get_logger` | دالة |
| `كورالوجيكس_هاندليرس_كورالوجيكس_كورالوجيكس_لوجير_سجل` | `coralogix.handlers.coralogix.CoralogixLogger.log` | دالة |
| `كورالوجيكس_هاندليرس_كورالوجيكس_كورالوجيكس_لوجير_ضبط_ديبوج_نمط` | `coralogix.handlers.coralogix.CoralogixLogger.set_debug_mode` | دالة |
| `كورالوجيكس_هاندليرس_كورالوجيكس_كورالوجيكس_لوجير_فلوش_ميساجيس` | `coralogix.handlers.coralogix.CoralogixLogger.flush_messages` | دالة |
| `كورالوجيكس_هاندليرس_كورالوجيكس_كورالوجيكس_لوجير_كونفيجور` | `coralogix.handlers.coralogix.CoralogixLogger.configure` | دالة |
| `كورالوجيكس_هاندليرس_كورالوجيكس_كورالوجيكس_لوجير_يميت` | `coralogix.handlers.coralogix.CoralogixLogger.emit` | دالة |
| `كورالوجيكس_هتب_كورالوجيكس_HTTP_سيندير` | `coralogix.http.CoralogixHTTPSender` | دالة |
| `كورالوجيكس_هتب_كورالوجيكس_HTTP_سيندير_جلب_وقت_تزامن` | `coralogix.http.CoralogixHTTPSender.get_time_sync` | دالة |
| `كورالوجيكس_هتب_كورالوجيكس_HTTP_سيندير_سيند_ريكويست` | `coralogix.http.CoralogixHTTPSender.send_request` | دالة |
| `كورالوجيكس_كونستانتس_كورالوجيكس_FAST_SEND_SPEED_ينتيرفال` | `coralogix.constants.Coralogix.FAST_SEND_SPEED_INTERVAL` | ثابت |
| `كورالوجيكس_كونستانتس_كورالوجيكس_HTTP_SEND_RETRY_COUNT` | `coralogix.constants.Coralogix.HTTP_SEND_RETRY_COUNT` | ثابت |
| `كورالوجيكس_كونستانتس_كورالوجيكس_HTTP_SEND_RETRY_ينتيرفال` | `coralogix.constants.Coralogix.HTTP_SEND_RETRY_INTERVAL` | ثابت |
| `كورالوجيكس_كونستانتس_كورالوجيكس_HTTP_مهلة` | `coralogix.constants.Coralogix.HTTP_TIMEOUT` | ثابت |
| `كورالوجيكس_كونستانتس_كورالوجيكس_LOG_FILE_NAME` | `coralogix.constants.Coralogix.LOG_FILE_NAME` | ثابت |
| `كورالوجيكس_كونستانتس_كورالوجيكس_MAX_LOG_CHUNK_SIZE` | `coralogix.constants.Coralogix.MAX_LOG_CHUNK_SIZE` | ثابت |
| `كورالوجيكس_كونستانتس_كورالوجيكس_MAX_LOG_بوفير_SIZE` | `coralogix.constants.Coralogix.MAX_LOG_BUFFER_SIZE` | ثابت |
| `كورالوجيكس_كونستانتس_كورالوجيكس_NO_APP_NAME` | `coralogix.constants.Coralogix.NO_APP_NAME` | ثابت |
| `كورالوجيكس_كونستانتس_كورالوجيكس_NO_SUB_سيستيم` | `coralogix.constants.Coralogix.NO_SUB_SYSTEM` | ثابت |
| `كورالوجيكس_كونستانتس_كورالوجيكس_SYNC_TIME_حدّث_ينتيرفال` | `coralogix.constants.Coralogix.SYNC_TIME_UPDATE_INTERVAL` | ثابت |
| `كورالوجيكس_كونستانتس_كورالوجيكس_TIME_DELAY_مهلة` | `coralogix.constants.Coralogix.TIME_DELAY_TIMEOUT` | ثابت |
| `كورالوجيكس_كونستانتس_كورالوجيكس_فيليد_بريفات_KEY` | `coralogix.constants.Coralogix.FAILED_PRIVATE_KEY` | ثابت |
| `كورالوجيكس_كونستانتس_كورالوجيكس_كورالوجيكس_LOG_URL` | `coralogix.constants.Coralogix.CORALOGIX_LOG_URL` | ثابت |
| `كورالوجيكس_كونستانتس_كورالوجيكس_كورالوجيكس_TIME_DELTA_URL` | `coralogix.constants.Coralogix.CORALOGIX_TIME_DELTA_URL` | ثابت |
| `كورالوجيكس_كونستانتس_كورالوجيكس_كورالوجيكس_كاتيجوري` | `coralogix.constants.Coralogix.CORALOGIX_CATEGORY` | ثابت |
| `كورالوجيكس_كونستانتس_كورالوجيكس_نورمال_SEND_SPEED_ينتيرفال` | `coralogix.constants.Coralogix.NORMAL_SEND_SPEED_INTERVAL` | ثابت |
