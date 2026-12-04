"""مولّد تلقائياً — مكتبة requests_cache لـ APL.

مكتبة requests_cache — تخزين مؤقت لطلبات HTTP للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية requests_cache، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REQUESTS_CACHE_FUNCS = {
    "ريكوستس_كاش_باتشير_احذف_منتهي_ريسبونسيس": "requests_cache.patcher.remove_expired_responses",
    "ريكوستس_كاش_باتشير_امسح": "requests_cache.patcher.clear",
    "ريكوستس_كاش_باتشير_جلب_ذاكرة_مؤقتة": "requests_cache.patcher.get_cache",
    "ريكوستس_كاش_باتشير_ديسابليد": "requests_cache.patcher.disabled",
    "ريكوستس_كاش_باتشير_هل_ينستاليد": "requests_cache.patcher.is_installed",
    "ريكوستس_كاش_باتشير_ونينستال_ذاكرة_مؤقتة": "requests_cache.patcher.uninstall_cache",
    "ريكوستس_كاش_باتشير_ينابليد": "requests_cache.patcher.enabled",
    "ريكوستس_كاش_باتشير_ينستال_ذاكرة_مؤقتة": "requests_cache.patcher.install_cache",
    "ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة": "requests_cache.backends.base.BaseCache",
    "ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_إنشاء_مفتاح": "requests_cache.backends.base.BaseCache.create_key",
    "ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_احذف": "requests_cache.backends.base.BaseCache.delete",
    "ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_احذف_منتهي_ريسبونسيس": "requests_cache.backends.base.BaseCache.remove_expired_responses",
    "ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_احذف_ورل": "requests_cache.backends.base.BaseCache.delete_url",
    "ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_احذف_ورلس": "requests_cache.backends.base.BaseCache.delete_urls",
    "ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_امسح": "requests_cache.backends.base.BaseCache.clear",
    "ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_بولك_احذف": "requests_cache.backends.base.BaseCache.bulk_delete",
    "ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_جلب_ريسبونس": "requests_cache.backends.base.BaseCache.get_response",
    "ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_حدّث": "requests_cache.backends.base.BaseCache.update",
    "ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_ريسبونس_عدد": "requests_cache.backends.base.BaseCache.response_count",
    "ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_ريسيت_يكسبيراتيون": "requests_cache.backends.base.BaseCache.reset_expiration",
    "ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_ساف_ريسبونس": "requests_cache.backends.base.BaseCache.save_response",
    "ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_صفّي": "requests_cache.backends.base.BaseCache.filter",
    "ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_قيم": "requests_cache.backends.base.BaseCache.values",
    "ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_مفاتيح": "requests_cache.backends.base.BaseCache.keys",
    "ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_يحتوي": "requests_cache.backends.base.BaseCache.contains",
    "ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_يملك_مفتاح": "requests_cache.backends.base.BaseCache.has_key",
    "ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_يملك_ورل": "requests_cache.backends.base.BaseCache.has_url",
    "ريكوستس_كاش_باكيندس_أساس_أساس_ستوراج": "requests_cache.backends.base.BaseStorage",
    "ريكوستس_كاش_باكيندس_أساس_أساس_ستوراج_بولك_احذف": "requests_cache.backends.base.BaseStorage.bulk_delete",
    "ريكوستس_كاش_باكيندس_أساس_قاموس_ستوراج": "requests_cache.backends.base.DictStorage",
    "ريكوستس_كاش_باكيندس_جريدفس_جريد_FS_بيكل_قاموس": "requests_cache.backends.gridfs.GridFSPickleDict",
    "ريكوستس_كاش_باكيندس_جريدفس_جريد_FS_بيكل_قاموس_امسح": "requests_cache.backends.gridfs.GridFSPickleDict.clear",
    "ريكوستس_كاش_باكيندس_جريدفس_جريد_FS_ذاكرة_مؤقتة": "requests_cache.backends.gridfs.GridFSCache",
    "ريكوستس_كاش_باكيندس_جريدفس_جريد_FS_ذاكرة_مؤقتة_احذف_منتهي_ريسبونسيس": "requests_cache.backends.gridfs.GridFSCache.remove_expired_responses",
    "ريكوستس_كاش_باكيندس_دينامودب_دينامو_دب_ذاكرة_مؤقتة": "requests_cache.backends.dynamodb.DynamoDbCache",
    "ريكوستس_كاش_باكيندس_دينامودب_دينامو_دب_قاموس": "requests_cache.backends.dynamodb.DynamoDbDict",
    "ريكوستس_كاش_باكيندس_دينامودب_دينامو_دب_قاموس_امسح": "requests_cache.backends.dynamodb.DynamoDbDict.clear",
    "ريكوستس_كاش_باكيندس_دينامودب_دينامو_دب_قاموس_بولك_احذف": "requests_cache.backends.dynamodb.DynamoDbDict.bulk_delete",
    "ريكوستس_كاش_باكيندس_دينامودب_دينامو_دب_قاموس_كومبوسيت_مفتاح": "requests_cache.backends.dynamodb.DynamoDbDict.composite_key",
    "ريكوستس_كاش_باكيندس_ريديس_ريديس_ذاكرة_مؤقتة": "requests_cache.backends.redis.RedisCache",
    "ريكوستس_كاش_باكيندس_ريديس_ريديس_قاموس": "requests_cache.backends.redis.RedisDict",
    "ريكوستس_كاش_باكيندس_ريديس_ريديس_قاموس_امسح": "requests_cache.backends.redis.RedisDict.clear",
    "ريكوستس_كاش_باكيندس_ريديس_ريديس_قاموس_بولك_احذف": "requests_cache.backends.redis.RedisDict.bulk_delete",
    "ريكوستس_كاش_باكيندس_ريديس_ريديس_قاموس_عناصر": "requests_cache.backends.redis.RedisDict.items",
    "ريكوستس_كاش_باكيندس_ريديس_ريديس_قاموس_قيم": "requests_cache.backends.redis.RedisDict.values",
    "ريكوستس_كاش_باكيندس_ريديس_ريديس_قاموس_مفاتيح": "requests_cache.backends.redis.RedisDict.keys",
    "ريكوستس_كاش_باكيندس_ريديس_ريديس_هاش_قاموس": "requests_cache.backends.redis.RedisHashDict",
    "ريكوستس_كاش_باكيندس_ريديس_ريديس_هاش_قاموس_امسح": "requests_cache.backends.redis.RedisHashDict.clear",
    "ريكوستس_كاش_باكيندس_ريديس_ريديس_هاش_قاموس_بولك_احذف": "requests_cache.backends.redis.RedisHashDict.bulk_delete",
    "ريكوستس_كاش_باكيندس_ريديس_ريديس_هاش_قاموس_عناصر": "requests_cache.backends.redis.RedisHashDict.items",
    "ريكوستس_كاش_باكيندس_ريديس_ريديس_هاش_قاموس_قيم": "requests_cache.backends.redis.RedisHashDict.values",
    "ريكوستس_كاش_باكيندس_ريديس_ريديس_هاش_قاموس_مفاتيح": "requests_cache.backends.redis.RedisHashDict.keys",
    "ريكوستس_كاش_باكيندس_سقليت_SQ_ليت_بيكل_قاموس": "requests_cache.backends.sqlite.SQLitePickleDict",
    "ريكوستس_كاش_باكيندس_سقليت_SQ_ليت_ذاكرة_مؤقتة": "requests_cache.backends.sqlite.SQLiteCache",
    "ريكوستس_كاش_باكيندس_سقليت_SQ_ليت_ذاكرة_مؤقتة_احذف_منتهي_ريسبونسيس": "requests_cache.backends.sqlite.SQLiteCache.remove_expired_responses",
    "ريكوستس_كاش_باكيندس_سقليت_SQ_ليت_ذاكرة_مؤقتة_امسح": "requests_cache.backends.sqlite.SQLiteCache.clear",
    "ريكوستس_كاش_باكيندس_سقليت_SQ_ليت_ذاكرة_مؤقتة_بولك_احذف": "requests_cache.backends.sqlite.SQLiteCache.bulk_delete",
    "ريكوستس_كاش_باكيندس_سقليت_SQ_ليت_قاموس": "requests_cache.backends.sqlite.SQLiteDict",
    "ريكوستس_كاش_باكيندس_سقليت_SQ_ليت_قاموس_أغلق": "requests_cache.backends.sqlite.SQLiteDict.close",
    "ريكوستس_كاش_باكيندس_سقليت_SQ_ليت_قاموس_امسح": "requests_cache.backends.sqlite.SQLiteDict.clear",
    "ريكوستس_كاش_باكيندس_سقليت_SQ_ليت_قاموس_بولك_احذف": "requests_cache.backends.sqlite.SQLiteDict.bulk_delete",
    "ريكوستس_كاش_باكيندس_سقليت_SQ_ليت_قاموس_بولك_كوميت": "requests_cache.backends.sqlite.SQLiteDict.bulk_commit",
    "ريكوستس_كاش_باكيندس_سقليت_SQ_ليت_قاموس_فاكوم": "requests_cache.backends.sqlite.SQLiteDict.vacuum",
    "ريكوستس_كاش_باكيندس_سقليت_SQ_ليت_قاموس_كونيكتيون": "requests_cache.backends.sqlite.SQLiteDict.connection",
    "ريكوستس_كاش_باكيندس_سقليت_SQ_ليت_قاموس_ينيت_دب": "requests_cache.backends.sqlite.SQLiteDict.init_db",
    "ريكوستس_كاش_باكيندس_سقليت_جلب_ذاكرة_مؤقتة_مسار": "requests_cache.backends.sqlite.get_cache_path",
    "ريكوستس_كاش_باكيندس_سقليت_سقليت_تيمبلات": "requests_cache.backends.sqlite.sqlite_template",
    "ريكوستس_كاش_باكيندس_فيليسيستيم_ملف_ذاكرة_مؤقتة": "requests_cache.backends.filesystem.FileCache",
    "ريكوستس_كاش_باكيندس_فيليسيستيم_ملف_ذاكرة_مؤقتة_احذف_منتهي_ريسبونسيس": "requests_cache.backends.filesystem.FileCache.remove_expired_responses",
    "ريكوستس_كاش_باكيندس_فيليسيستيم_ملف_ذاكرة_مؤقتة_امسح": "requests_cache.backends.filesystem.FileCache.clear",
    "ريكوستس_كاش_باكيندس_فيليسيستيم_ملف_ذاكرة_مؤقتة_باثس": "requests_cache.backends.filesystem.FileCache.paths",
    "ريكوستس_كاش_باكيندس_فيليسيستيم_ملف_قاموس": "requests_cache.backends.filesystem.FileDict",
    "ريكوستس_كاش_باكيندس_فيليسيستيم_ملف_قاموس_امسح": "requests_cache.backends.filesystem.FileDict.clear",
    "ريكوستس_كاش_باكيندس_فيليسيستيم_ملف_قاموس_باثس": "requests_cache.backends.filesystem.FileDict.paths",
    "ريكوستس_كاش_باكيندس_فيليسيستيم_ملف_قاموس_مفاتيح": "requests_cache.backends.filesystem.FileDict.keys",
    "ريكوستس_كاش_باكيندس_مونجودب_مونجو_بيكل_قاموس": "requests_cache.backends.mongodb.MongoPickleDict",
    "ريكوستس_كاش_باكيندس_مونجودب_مونجو_ذاكرة_مؤقتة": "requests_cache.backends.mongodb.MongoCache",
    "ريكوستس_كاش_باكيندس_مونجودب_مونجو_قاموس": "requests_cache.backends.mongodb.MongoDict",
    "ريكوستس_كاش_باكيندس_مونجودب_مونجو_قاموس_امسح": "requests_cache.backends.mongodb.MongoDict.clear",
    "ريكوستس_كاش_باكيندس_مونجودب_مونجو_قاموس_بولك_احذف": "requests_cache.backends.mongodb.MongoDict.bulk_delete",
    "ريكوستس_كاش_باكيندس_ينيت_باكيند": "requests_cache.backends.init_backend",
    "ريكوستس_كاش_بوليسي_اكتيونس_جلب_ذاكرة_مؤقتة_ديريكتيفيس": "requests_cache.policy.actions.get_cache_directives",
    "ريكوستس_كاش_بوليسي_اكتيونس_جلب_ورل_يكسبيراتيون": "requests_cache.policy.actions.get_url_expiration",
    "ريكوستس_كاش_بوليسي_اكتيونس_جلب_يكسبيراتيون_تاريخ_ووقت": "requests_cache.policy.actions.get_expiration_datetime",
    "ريكوستس_كاش_بوليسي_اكتيونس_جلب_يكسبيراتيون_ثوانٍ": "requests_cache.policy.actions.get_expiration_seconds",
    "ريكوستس_كاش_بوليسي_اكتيونس_ذاكرة_مؤقتة_اكتيونس": "requests_cache.policy.actions.CacheActions",
    "ريكوستس_كاش_بوليسي_اكتيونس_ذاكرة_مؤقتة_اكتيونس_حدّث_فروم_ريسبونس": "requests_cache.policy.actions.CacheActions.update_from_response",
    "ريكوستس_كاش_بوليسي_اكتيونس_ذاكرة_مؤقتة_اكتيونس_حدّث_فروم_مخزّن_ريسبونس": "requests_cache.policy.actions.CacheActions.update_from_cached_response",
    "ريكوستس_كاش_بوليسي_اكتيونس_ذاكرة_مؤقتة_اكتيونس_فروم_ريكويست": "requests_cache.policy.actions.CacheActions.from_request",
    "ريكوستس_كاش_ذاكرة_مؤقتة_مفاتيح_إنشاء_مفتاح": "requests_cache.cache_keys.create_key",
    "ريكوستس_كاش_ذاكرة_مؤقتة_مفاتيح_جلب_ماتشيد_هيديرس": "requests_cache.cache_keys.get_matched_headers",
    "ريكوستس_كاش_ذاكرة_مؤقتة_مفاتيح_ديكود": "requests_cache.cache_keys.decode",
    "ريكوستس_كاش_ذاكرة_مؤقتة_مفاتيح_ريداكت_ريسبونس": "requests_cache.cache_keys.redact_response",
    "ريكوستس_كاش_ذاكرة_مؤقتة_مفاتيح_صفّي_رتّب_جسون": "requests_cache.cache_keys.filter_sort_json",
    "ريكوستس_كاش_ذاكرة_مؤقتة_مفاتيح_صفّي_رتّب_قائمة": "requests_cache.cache_keys.filter_sort_list",
    "ريكوستس_كاش_ذاكرة_مؤقتة_مفاتيح_صفّي_رتّب_قاموس": "requests_cache.cache_keys.filter_sort_dict",
    "ريكوستس_كاش_ذاكرة_مؤقتة_مفاتيح_نورماليز_بارامس": "requests_cache.cache_keys.normalize_params",
    "ريكوستس_كاش_ذاكرة_مؤقتة_مفاتيح_نورماليز_بودي": "requests_cache.cache_keys.normalize_body",
    "ريكوستس_كاش_ذاكرة_مؤقتة_مفاتيح_نورماليز_جسون_بودي": "requests_cache.cache_keys.normalize_json_body",
    "ريكوستس_كاش_ذاكرة_مؤقتة_مفاتيح_نورماليز_ريكويست": "requests_cache.cache_keys.normalize_request",
    "ريكوستس_كاش_ذاكرة_مؤقتة_مفاتيح_نورماليز_هيديرس": "requests_cache.cache_keys.normalize_headers",
    "ريكوستس_كاش_ذاكرة_مؤقتة_مفاتيح_نورماليز_ورل": "requests_cache.cache_keys.normalize_url",
    "ريكوستس_كاش_ذاكرة_مؤقتة_مفاتيح_ينكود": "requests_cache.cache_keys.encode",
    "ريكوستس_كاش_سيرياليزيرس_بريكونف_ساف_بيكل_سيرياليزير": "requests_cache.serializers.preconf.safe_pickle_serializer",
    "ريكوستس_كاش_سيرياليزيرس_بريكونف_سيجنير_ستاج": "requests_cache.serializers.preconf.signer_stage",
    "ريكوستس_كاش_سيرياليزيرس_بريكونف_ماك_ستاج": "requests_cache.serializers.preconf.make_stage",
    "ريكوستس_كاش_سيرياليزيرس_بيبيلين_ستاج": "requests_cache.serializers.pipeline.Stage",
    "ريكوستس_كاش_سيرياليزيرس_بيبيلين_سيرياليزير_بيبيلين": "requests_cache.serializers.pipeline.SerializerPipeline",
    "ريكوستس_كاش_سيرياليزيرس_بيبيلين_سيرياليزير_بيبيلين_دومبس": "requests_cache.serializers.pipeline.SerializerPipeline.dumps",
    "ريكوستس_كاش_سيرياليزيرس_بيبيلين_سيرياليزير_بيبيلين_لودس": "requests_cache.serializers.pipeline.SerializerPipeline.loads",
    "ريكوستس_كاش_سيرياليزيرس_كاترس_كاتر_ستاج": "requests_cache.serializers.cattrs.CattrStage",
    "ريكوستس_كاش_سيرياليزيرس_كاترس_كاتر_ستاج_دومبس": "requests_cache.serializers.cattrs.CattrStage.dumps",
    "ريكوستس_كاش_سيرياليزيرس_كاترس_كاتر_ستاج_لودس": "requests_cache.serializers.cattrs.CattrStage.loads",
    "ريكوستس_كاش_سيرياليزيرس_كاترس_ينيت_كونفيرتير": "requests_cache.serializers.cattrs.init_converter",
    "ريكوستس_كاش_سيرياليزيرس_ينيت_سيرياليزير": "requests_cache.serializers.init_serializer",
    "ريكوستس_كاش_سيسيون_باتش_فورم_باونداري": "requests_cache.session.patch_form_boundary",
    "ريكوستس_كاش_سيسيون_ذاكرة_مؤقتة_ميكسين": "requests_cache.session.CacheMixin",
    "ريكوستس_كاش_سيسيون_ذاكرة_مؤقتة_ميكسين_احذف_منتهي_ريسبونسيس": "requests_cache.session.CacheMixin.remove_expired_responses",
    "ريكوستس_كاش_سيسيون_ذاكرة_مؤقتة_ميكسين_ذاكرة_مؤقتة_ديسابليد": "requests_cache.session.CacheMixin.cache_disabled",
    "ريكوستس_كاش_سيسيون_ذاكرة_مؤقتة_ميكسين_ريكويست": "requests_cache.session.CacheMixin.request",
    "ريكوستس_كاش_سيسيون_ذاكرة_مؤقتة_ميكسين_سيند": "requests_cache.session.CacheMixin.send",
    "ريكوستس_كاش_سيسيون_مخزّن_سيسيون": "requests_cache.session.CachedSession",
    "ريكوستس_كاش_موديلس_راو_ريسبونس_مخزّن_HTTP_ريسبونس": "requests_cache.models.raw_response.CachedHTTPResponse",
    "ريكوستس_كاش_موديلس_راو_ريسبونس_مخزّن_HTTP_ريسبونس_اقرأ": "requests_cache.models.raw_response.CachedHTTPResponse.read",
    "ريكوستس_كاش_موديلس_راو_ريسبونس_مخزّن_HTTP_ريسبونس_تدفق": "requests_cache.models.raw_response.CachedHTTPResponse.stream",
    "ريكوستس_كاش_موديلس_راو_ريسبونس_مخزّن_HTTP_ريسبونس_ريسيت": "requests_cache.models.raw_response.CachedHTTPResponse.reset",
    "ريكوستس_كاش_موديلس_راو_ريسبونس_مخزّن_HTTP_ريسبونس_ريليس_كون": "requests_cache.models.raw_response.CachedHTTPResponse.release_conn",
    "ريكوستس_كاش_موديلس_راو_ريسبونس_مخزّن_HTTP_ريسبونس_ضبط_كونتينت": "requests_cache.models.raw_response.CachedHTTPResponse.set_content",
    "ريكوستس_كاش_موديلس_راو_ريسبونس_مخزّن_HTTP_ريسبونس_فروم_ريسبونس": "requests_cache.models.raw_response.CachedHTTPResponse.from_response",
    "ريكوستس_كاش_موديلس_ريسبونس_ضبط_ريسبونس_ديفاولتس": "requests_cache.models.response.set_response_defaults",
    "ريكوستس_كاش_موديلس_ريسبونس_فورمات_تاريخ_ووقت": "requests_cache.models.response.format_datetime",
    "ريكوستس_كاش_موديلس_ريسبونس_فورمات_ملف_حجم": "requests_cache.models.response.format_file_size",
    "ريكوستس_كاش_موديلس_ريسبونس_مخزّن_ريسبونس": "requests_cache.models.response.CachedResponse",
    "ريكوستس_كاش_موديلس_ريسبونس_مخزّن_ريسبونس_ريفاليدات": "requests_cache.models.response.CachedResponse.revalidate",
    "ريكوستس_كاش_موديلس_ريسبونس_مخزّن_ريسبونس_فروم_ريسبونس": "requests_cache.models.response.CachedResponse.from_response",
    "ريكوستس_كاش_موديلس_ريكويست_مخزّن_ريكويست": "requests_cache.models.request.CachedRequest",
    "ريكوستس_كاش_موديلس_ريكويست_مخزّن_ريكويست_انسخ": "requests_cache.models.request.CachedRequest.copy",
    "ريكوستس_كاش_موديلس_ريكويست_مخزّن_ريكويست_بريبار": "requests_cache.models.request.CachedRequest.prepare",
    "ريكوستس_كاش_موديلس_ريكويست_مخزّن_ريكويست_فروم_ريكويست": "requests_cache.models.request.CachedRequest.from_request",
}

REQUESTS_CACHE_CONSTS = {
    "ريكوستس_كاش_DO_NOT_CACHE": "requests_cache.DO_NOT_CACHE",
    "ريكوستس_كاش_NEVER_انتهاء": "requests_cache.NEVER_EXPIRE",
    "ريكوستس_كاش_TYPE_تشيكينج": "requests_cache.TYPE_CHECKING",
    "ريكوستس_كاش_باكيندس_سقليت_سقليت_MAX_فاريابل_رقم": "requests_cache.backends.sqlite.SQLITE_MAX_VARIABLE_NUMBER",
    "ريكوستس_كاش_باكيندس_سقليت_ميموري_URI": "requests_cache.backends.sqlite.MEMORY_URI",
    "ريكوستس_كاش_بوليسي_DO_NOT_CACHE": "requests_cache.policy.DO_NOT_CACHE",
    "ريكوستس_كاش_بوليسي_NEVER_انتهاء": "requests_cache.policy.NEVER_EXPIRE",
    "ريكوستس_كاش_بوليسي_TYPE_تشيكينج": "requests_cache.policy.TYPE_CHECKING",
    "ريكوستس_كاش_بوليسي_اكتيونس_DO_NOT_CACHE": "requests_cache.policy.actions.DO_NOT_CACHE",
    "ريكوستس_كاش_بوليسي_اكتيونس_NEVER_انتهاء": "requests_cache.policy.actions.NEVER_EXPIRE",
    "ريكوستس_كاش_بوليسي_اكتيونس_TYPE_تشيكينج": "requests_cache.policy.actions.TYPE_CHECKING",
    "ريكوستس_كاش_ذاكرة_مؤقتة_كونترول_DO_NOT_CACHE": "requests_cache.cache_control.DO_NOT_CACHE",
    "ريكوستس_كاش_ذاكرة_مؤقتة_كونترول_NEVER_انتهاء": "requests_cache.cache_control.NEVER_EXPIRE",
    "ريكوستس_كاش_ذاكرة_مؤقتة_كونترول_TYPE_تشيكينج": "requests_cache.cache_control.TYPE_CHECKING",
    "ريكوستس_كاش_ذاكرة_مؤقتة_مفاتيح_MAX_NORM_BODY_SIZE": "requests_cache.cache_keys.MAX_NORM_BODY_SIZE",
    "ريكوستس_كاش_ذاكرة_مؤقتة_مفاتيح_TYPE_تشيكينج": "requests_cache.cache_keys.TYPE_CHECKING",
    "ريكوستس_كاش_سيسيون_TYPE_تشيكينج": "requests_cache.session.TYPE_CHECKING",
    "ريكوستس_كاش_موديلس_ريسبونس_TYPE_تشيكينج": "requests_cache.models.response.TYPE_CHECKING",
    "ريكوستس_كاش_موديلس_ريسبونس_تاريخ_ووقت_فورمات": "requests_cache.models.response.DATETIME_FORMAT",
}

IMPORT_MODULES = ['requests_cache', 'requests_cache.backends', 'requests_cache.backends.base', 'requests_cache.backends.dynamodb', 'requests_cache.backends.filesystem', 'requests_cache.backends.gridfs', 'requests_cache.backends.mongodb', 'requests_cache.backends.redis', 'requests_cache.backends.sqlite', 'requests_cache.cache_control', 'requests_cache.cache_keys', 'requests_cache.models.raw_response', 'requests_cache.models.request', 'requests_cache.models.response', 'requests_cache.patcher', 'requests_cache.policy', 'requests_cache.policy.actions', 'requests_cache.serializers', 'requests_cache.serializers.cattrs', 'requests_cache.serializers.pipeline', 'requests_cache.serializers.preconf', 'requests_cache.session']
IMPORT_CHECK = r"(?<![\w.])(?:requests_cache)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REQUESTS_CACHE_HELP = [
    "# requests_cache - مكتبة requests_cache — تخزين مؤقت لطلبات HTTP للغة APL",
]

_REQUESTS_CACHE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _requests_cache_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REQUESTS_CACHE_CONSTS:
        return REQUESTS_CACHE_CONSTS[word]
    if word in REQUESTS_CACHE_FUNCS:
        return REQUESTS_CACHE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REQUESTS_CACHE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REQUESTS_CACHE_TOKEN.sub(_requests_cache_replace, text)
