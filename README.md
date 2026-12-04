# مكتبة requests_cache للغة APL

مكتبة requests_cache — تخزين مؤقت لطلبات HTTP للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `requests_cache`.

## التثبيت

```
عمار مكتبة تحميل requests_cache
```

أو من داخل مشروعك:

```apl
استورد requests_cache
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `requests_cache`، فلازم تكون متسطبة:

```
pip install requests-cache
```

## الكلمات اللي بتضيفها

**158 عنصراً عربياً** (الدوال: 139، الثوابت: 19).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريكوستس_كاش_باتشير_احذف_منتهي_ريسبونسيس` | `requests_cache.patcher.remove_expired_responses` | دالة |
| `ريكوستس_كاش_باتشير_امسح` | `requests_cache.patcher.clear` | دالة |
| `ريكوستس_كاش_باتشير_جلب_ذاكرة_مؤقتة` | `requests_cache.patcher.get_cache` | دالة |
| `ريكوستس_كاش_باتشير_ديسابليد` | `requests_cache.patcher.disabled` | دالة |
| `ريكوستس_كاش_باتشير_هل_ينستاليد` | `requests_cache.patcher.is_installed` | دالة |
| `ريكوستس_كاش_باتشير_ونينستال_ذاكرة_مؤقتة` | `requests_cache.patcher.uninstall_cache` | دالة |
| `ريكوستس_كاش_باتشير_ينابليد` | `requests_cache.patcher.enabled` | دالة |
| `ريكوستس_كاش_باتشير_ينستال_ذاكرة_مؤقتة` | `requests_cache.patcher.install_cache` | دالة |
| `ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة` | `requests_cache.backends.base.BaseCache` | دالة |
| `ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_إنشاء_مفتاح` | `requests_cache.backends.base.BaseCache.create_key` | دالة |
| `ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_احذف` | `requests_cache.backends.base.BaseCache.delete` | دالة |
| `ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_احذف_منتهي_ريسبونسيس` | `requests_cache.backends.base.BaseCache.remove_expired_responses` | دالة |
| `ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_احذف_ورل` | `requests_cache.backends.base.BaseCache.delete_url` | دالة |
| `ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_احذف_ورلس` | `requests_cache.backends.base.BaseCache.delete_urls` | دالة |
| `ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_امسح` | `requests_cache.backends.base.BaseCache.clear` | دالة |
| `ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_بولك_احذف` | `requests_cache.backends.base.BaseCache.bulk_delete` | دالة |
| `ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_جلب_ريسبونس` | `requests_cache.backends.base.BaseCache.get_response` | دالة |
| `ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_حدّث` | `requests_cache.backends.base.BaseCache.update` | دالة |
| `ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_ريسبونس_عدد` | `requests_cache.backends.base.BaseCache.response_count` | دالة |
| `ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_ريسيت_يكسبيراتيون` | `requests_cache.backends.base.BaseCache.reset_expiration` | دالة |
| `ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_ساف_ريسبونس` | `requests_cache.backends.base.BaseCache.save_response` | دالة |
| `ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_صفّي` | `requests_cache.backends.base.BaseCache.filter` | دالة |
| `ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_قيم` | `requests_cache.backends.base.BaseCache.values` | دالة |
| `ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_مفاتيح` | `requests_cache.backends.base.BaseCache.keys` | دالة |
| `ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_يحتوي` | `requests_cache.backends.base.BaseCache.contains` | دالة |
| `ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_يملك_مفتاح` | `requests_cache.backends.base.BaseCache.has_key` | دالة |
| `ريكوستس_كاش_باكيندس_أساس_أساس_ذاكرة_مؤقتة_يملك_ورل` | `requests_cache.backends.base.BaseCache.has_url` | دالة |
| `ريكوستس_كاش_باكيندس_أساس_أساس_ستوراج` | `requests_cache.backends.base.BaseStorage` | دالة |
| `ريكوستس_كاش_باكيندس_أساس_أساس_ستوراج_بولك_احذف` | `requests_cache.backends.base.BaseStorage.bulk_delete` | دالة |
| `ريكوستس_كاش_باكيندس_أساس_قاموس_ستوراج` | `requests_cache.backends.base.DictStorage` | دالة |
| `ريكوستس_كاش_باكيندس_جريدفس_جريد_FS_بيكل_قاموس` | `requests_cache.backends.gridfs.GridFSPickleDict` | دالة |
| `ريكوستس_كاش_باكيندس_جريدفس_جريد_FS_بيكل_قاموس_امسح` | `requests_cache.backends.gridfs.GridFSPickleDict.clear` | دالة |
| `ريكوستس_كاش_باكيندس_جريدفس_جريد_FS_ذاكرة_مؤقتة` | `requests_cache.backends.gridfs.GridFSCache` | دالة |
| `ريكوستس_كاش_باكيندس_جريدفس_جريد_FS_ذاكرة_مؤقتة_احذف_منتهي_ريسبونسيس` | `requests_cache.backends.gridfs.GridFSCache.remove_expired_responses` | دالة |
| `ريكوستس_كاش_باكيندس_دينامودب_دينامو_دب_ذاكرة_مؤقتة` | `requests_cache.backends.dynamodb.DynamoDbCache` | دالة |
| `ريكوستس_كاش_باكيندس_دينامودب_دينامو_دب_قاموس` | `requests_cache.backends.dynamodb.DynamoDbDict` | دالة |
| `ريكوستس_كاش_باكيندس_دينامودب_دينامو_دب_قاموس_امسح` | `requests_cache.backends.dynamodb.DynamoDbDict.clear` | دالة |
| `ريكوستس_كاش_باكيندس_دينامودب_دينامو_دب_قاموس_بولك_احذف` | `requests_cache.backends.dynamodb.DynamoDbDict.bulk_delete` | دالة |
| `ريكوستس_كاش_باكيندس_دينامودب_دينامو_دب_قاموس_كومبوسيت_مفتاح` | `requests_cache.backends.dynamodb.DynamoDbDict.composite_key` | دالة |
| `ريكوستس_كاش_باكيندس_ريديس_ريديس_ذاكرة_مؤقتة` | `requests_cache.backends.redis.RedisCache` | دالة |
| `ريكوستس_كاش_باكيندس_ريديس_ريديس_قاموس` | `requests_cache.backends.redis.RedisDict` | دالة |
| `ريكوستس_كاش_باكيندس_ريديس_ريديس_قاموس_امسح` | `requests_cache.backends.redis.RedisDict.clear` | دالة |
| `ريكوستس_كاش_باكيندس_ريديس_ريديس_قاموس_بولك_احذف` | `requests_cache.backends.redis.RedisDict.bulk_delete` | دالة |
| `ريكوستس_كاش_باكيندس_ريديس_ريديس_قاموس_عناصر` | `requests_cache.backends.redis.RedisDict.items` | دالة |
| `ريكوستس_كاش_باكيندس_ريديس_ريديس_قاموس_قيم` | `requests_cache.backends.redis.RedisDict.values` | دالة |
| `ريكوستس_كاش_باكيندس_ريديس_ريديس_قاموس_مفاتيح` | `requests_cache.backends.redis.RedisDict.keys` | دالة |
| `ريكوستس_كاش_باكيندس_ريديس_ريديس_هاش_قاموس` | `requests_cache.backends.redis.RedisHashDict` | دالة |
| `ريكوستس_كاش_باكيندس_ريديس_ريديس_هاش_قاموس_امسح` | `requests_cache.backends.redis.RedisHashDict.clear` | دالة |
| `ريكوستس_كاش_باكيندس_ريديس_ريديس_هاش_قاموس_بولك_احذف` | `requests_cache.backends.redis.RedisHashDict.bulk_delete` | دالة |
| `ريكوستس_كاش_باكيندس_ريديس_ريديس_هاش_قاموس_عناصر` | `requests_cache.backends.redis.RedisHashDict.items` | دالة |
| `ريكوستس_كاش_باكيندس_ريديس_ريديس_هاش_قاموس_قيم` | `requests_cache.backends.redis.RedisHashDict.values` | دالة |
| `ريكوستس_كاش_باكيندس_ريديس_ريديس_هاش_قاموس_مفاتيح` | `requests_cache.backends.redis.RedisHashDict.keys` | دالة |
| `ريكوستس_كاش_باكيندس_سقليت_SQ_ليت_بيكل_قاموس` | `requests_cache.backends.sqlite.SQLitePickleDict` | دالة |
| `ريكوستس_كاش_باكيندس_سقليت_SQ_ليت_ذاكرة_مؤقتة` | `requests_cache.backends.sqlite.SQLiteCache` | دالة |
| `ريكوستس_كاش_باكيندس_سقليت_SQ_ليت_ذاكرة_مؤقتة_احذف_منتهي_ريسبونسيس` | `requests_cache.backends.sqlite.SQLiteCache.remove_expired_responses` | دالة |
| `ريكوستس_كاش_باكيندس_سقليت_SQ_ليت_ذاكرة_مؤقتة_امسح` | `requests_cache.backends.sqlite.SQLiteCache.clear` | دالة |
| `ريكوستس_كاش_باكيندس_سقليت_SQ_ليت_ذاكرة_مؤقتة_بولك_احذف` | `requests_cache.backends.sqlite.SQLiteCache.bulk_delete` | دالة |
| `ريكوستس_كاش_باكيندس_سقليت_SQ_ليت_قاموس` | `requests_cache.backends.sqlite.SQLiteDict` | دالة |
| `ريكوستس_كاش_باكيندس_سقليت_SQ_ليت_قاموس_أغلق` | `requests_cache.backends.sqlite.SQLiteDict.close` | دالة |
| `ريكوستس_كاش_باكيندس_سقليت_SQ_ليت_قاموس_امسح` | `requests_cache.backends.sqlite.SQLiteDict.clear` | دالة |
| `ريكوستس_كاش_باكيندس_سقليت_SQ_ليت_قاموس_بولك_احذف` | `requests_cache.backends.sqlite.SQLiteDict.bulk_delete` | دالة |
| `ريكوستس_كاش_باكيندس_سقليت_SQ_ليت_قاموس_بولك_كوميت` | `requests_cache.backends.sqlite.SQLiteDict.bulk_commit` | دالة |
| `ريكوستس_كاش_باكيندس_سقليت_SQ_ليت_قاموس_فاكوم` | `requests_cache.backends.sqlite.SQLiteDict.vacuum` | دالة |
| `ريكوستس_كاش_باكيندس_سقليت_SQ_ليت_قاموس_كونيكتيون` | `requests_cache.backends.sqlite.SQLiteDict.connection` | دالة |
| `ريكوستس_كاش_باكيندس_سقليت_SQ_ليت_قاموس_ينيت_دب` | `requests_cache.backends.sqlite.SQLiteDict.init_db` | دالة |
| `ريكوستس_كاش_باكيندس_سقليت_جلب_ذاكرة_مؤقتة_مسار` | `requests_cache.backends.sqlite.get_cache_path` | دالة |
| `ريكوستس_كاش_باكيندس_سقليت_سقليت_تيمبلات` | `requests_cache.backends.sqlite.sqlite_template` | دالة |
| `ريكوستس_كاش_باكيندس_فيليسيستيم_ملف_ذاكرة_مؤقتة` | `requests_cache.backends.filesystem.FileCache` | دالة |
| `ريكوستس_كاش_باكيندس_فيليسيستيم_ملف_ذاكرة_مؤقتة_احذف_منتهي_ريسبونسيس` | `requests_cache.backends.filesystem.FileCache.remove_expired_responses` | دالة |
| `ريكوستس_كاش_باكيندس_فيليسيستيم_ملف_ذاكرة_مؤقتة_امسح` | `requests_cache.backends.filesystem.FileCache.clear` | دالة |
| `ريكوستس_كاش_باكيندس_فيليسيستيم_ملف_ذاكرة_مؤقتة_باثس` | `requests_cache.backends.filesystem.FileCache.paths` | دالة |
| `ريكوستس_كاش_باكيندس_فيليسيستيم_ملف_قاموس` | `requests_cache.backends.filesystem.FileDict` | دالة |
| `ريكوستس_كاش_باكيندس_فيليسيستيم_ملف_قاموس_امسح` | `requests_cache.backends.filesystem.FileDict.clear` | دالة |
| `ريكوستس_كاش_باكيندس_فيليسيستيم_ملف_قاموس_باثس` | `requests_cache.backends.filesystem.FileDict.paths` | دالة |
| `ريكوستس_كاش_باكيندس_فيليسيستيم_ملف_قاموس_مفاتيح` | `requests_cache.backends.filesystem.FileDict.keys` | دالة |
| `ريكوستس_كاش_باكيندس_مونجودب_مونجو_بيكل_قاموس` | `requests_cache.backends.mongodb.MongoPickleDict` | دالة |
| `ريكوستس_كاش_باكيندس_مونجودب_مونجو_ذاكرة_مؤقتة` | `requests_cache.backends.mongodb.MongoCache` | دالة |
| `ريكوستس_كاش_باكيندس_مونجودب_مونجو_قاموس` | `requests_cache.backends.mongodb.MongoDict` | دالة |
| `ريكوستس_كاش_باكيندس_مونجودب_مونجو_قاموس_امسح` | `requests_cache.backends.mongodb.MongoDict.clear` | دالة |
| `ريكوستس_كاش_باكيندس_مونجودب_مونجو_قاموس_بولك_احذف` | `requests_cache.backends.mongodb.MongoDict.bulk_delete` | دالة |
| `ريكوستس_كاش_باكيندس_ينيت_باكيند` | `requests_cache.backends.init_backend` | دالة |
| `ريكوستس_كاش_بوليسي_اكتيونس_جلب_ذاكرة_مؤقتة_ديريكتيفيس` | `requests_cache.policy.actions.get_cache_directives` | دالة |
| `ريكوستس_كاش_بوليسي_اكتيونس_جلب_ورل_يكسبيراتيون` | `requests_cache.policy.actions.get_url_expiration` | دالة |
| `ريكوستس_كاش_بوليسي_اكتيونس_جلب_يكسبيراتيون_تاريخ_ووقت` | `requests_cache.policy.actions.get_expiration_datetime` | دالة |
| `ريكوستس_كاش_بوليسي_اكتيونس_جلب_يكسبيراتيون_ثوانٍ` | `requests_cache.policy.actions.get_expiration_seconds` | دالة |
| `ريكوستس_كاش_بوليسي_اكتيونس_ذاكرة_مؤقتة_اكتيونس` | `requests_cache.policy.actions.CacheActions` | دالة |
| `ريكوستس_كاش_بوليسي_اكتيونس_ذاكرة_مؤقتة_اكتيونس_حدّث_فروم_ريسبونس` | `requests_cache.policy.actions.CacheActions.update_from_response` | دالة |
| `ريكوستس_كاش_بوليسي_اكتيونس_ذاكرة_مؤقتة_اكتيونس_حدّث_فروم_مخزّن_ريسبونس` | `requests_cache.policy.actions.CacheActions.update_from_cached_response` | دالة |
| `ريكوستس_كاش_بوليسي_اكتيونس_ذاكرة_مؤقتة_اكتيونس_فروم_ريكويست` | `requests_cache.policy.actions.CacheActions.from_request` | دالة |
| `ريكوستس_كاش_ذاكرة_مؤقتة_مفاتيح_إنشاء_مفتاح` | `requests_cache.cache_keys.create_key` | دالة |
| `ريكوستس_كاش_ذاكرة_مؤقتة_مفاتيح_جلب_ماتشيد_هيديرس` | `requests_cache.cache_keys.get_matched_headers` | دالة |
| `ريكوستس_كاش_ذاكرة_مؤقتة_مفاتيح_ديكود` | `requests_cache.cache_keys.decode` | دالة |
| `ريكوستس_كاش_ذاكرة_مؤقتة_مفاتيح_ريداكت_ريسبونس` | `requests_cache.cache_keys.redact_response` | دالة |
| `ريكوستس_كاش_ذاكرة_مؤقتة_مفاتيح_صفّي_رتّب_جسون` | `requests_cache.cache_keys.filter_sort_json` | دالة |
| `ريكوستس_كاش_ذاكرة_مؤقتة_مفاتيح_صفّي_رتّب_قائمة` | `requests_cache.cache_keys.filter_sort_list` | دالة |
| `ريكوستس_كاش_ذاكرة_مؤقتة_مفاتيح_صفّي_رتّب_قاموس` | `requests_cache.cache_keys.filter_sort_dict` | دالة |
| `ريكوستس_كاش_ذاكرة_مؤقتة_مفاتيح_نورماليز_بارامس` | `requests_cache.cache_keys.normalize_params` | دالة |
| `ريكوستس_كاش_ذاكرة_مؤقتة_مفاتيح_نورماليز_بودي` | `requests_cache.cache_keys.normalize_body` | دالة |
| `ريكوستس_كاش_ذاكرة_مؤقتة_مفاتيح_نورماليز_جسون_بودي` | `requests_cache.cache_keys.normalize_json_body` | دالة |
| `ريكوستس_كاش_ذاكرة_مؤقتة_مفاتيح_نورماليز_ريكويست` | `requests_cache.cache_keys.normalize_request` | دالة |
| `ريكوستس_كاش_ذاكرة_مؤقتة_مفاتيح_نورماليز_هيديرس` | `requests_cache.cache_keys.normalize_headers` | دالة |
| `ريكوستس_كاش_ذاكرة_مؤقتة_مفاتيح_نورماليز_ورل` | `requests_cache.cache_keys.normalize_url` | دالة |
| `ريكوستس_كاش_ذاكرة_مؤقتة_مفاتيح_ينكود` | `requests_cache.cache_keys.encode` | دالة |
| `ريكوستس_كاش_سيرياليزيرس_بريكونف_ساف_بيكل_سيرياليزير` | `requests_cache.serializers.preconf.safe_pickle_serializer` | دالة |
| `ريكوستس_كاش_سيرياليزيرس_بريكونف_سيجنير_ستاج` | `requests_cache.serializers.preconf.signer_stage` | دالة |
| `ريكوستس_كاش_سيرياليزيرس_بريكونف_ماك_ستاج` | `requests_cache.serializers.preconf.make_stage` | دالة |
| `ريكوستس_كاش_سيرياليزيرس_بيبيلين_ستاج` | `requests_cache.serializers.pipeline.Stage` | دالة |
| `ريكوستس_كاش_سيرياليزيرس_بيبيلين_سيرياليزير_بيبيلين` | `requests_cache.serializers.pipeline.SerializerPipeline` | دالة |
| `ريكوستس_كاش_سيرياليزيرس_بيبيلين_سيرياليزير_بيبيلين_دومبس` | `requests_cache.serializers.pipeline.SerializerPipeline.dumps` | دالة |
| `ريكوستس_كاش_سيرياليزيرس_بيبيلين_سيرياليزير_بيبيلين_لودس` | `requests_cache.serializers.pipeline.SerializerPipeline.loads` | دالة |
| `ريكوستس_كاش_سيرياليزيرس_كاترس_كاتر_ستاج` | `requests_cache.serializers.cattrs.CattrStage` | دالة |
| `ريكوستس_كاش_سيرياليزيرس_كاترس_كاتر_ستاج_دومبس` | `requests_cache.serializers.cattrs.CattrStage.dumps` | دالة |
| `ريكوستس_كاش_سيرياليزيرس_كاترس_كاتر_ستاج_لودس` | `requests_cache.serializers.cattrs.CattrStage.loads` | دالة |
| `ريكوستس_كاش_سيرياليزيرس_كاترس_ينيت_كونفيرتير` | `requests_cache.serializers.cattrs.init_converter` | دالة |
| `ريكوستس_كاش_سيرياليزيرس_ينيت_سيرياليزير` | `requests_cache.serializers.init_serializer` | دالة |
| `ريكوستس_كاش_سيسيون_باتش_فورم_باونداري` | `requests_cache.session.patch_form_boundary` | دالة |
| `ريكوستس_كاش_سيسيون_ذاكرة_مؤقتة_ميكسين` | `requests_cache.session.CacheMixin` | دالة |
| `ريكوستس_كاش_سيسيون_ذاكرة_مؤقتة_ميكسين_احذف_منتهي_ريسبونسيس` | `requests_cache.session.CacheMixin.remove_expired_responses` | دالة |
| `ريكوستس_كاش_سيسيون_ذاكرة_مؤقتة_ميكسين_ذاكرة_مؤقتة_ديسابليد` | `requests_cache.session.CacheMixin.cache_disabled` | دالة |
| `ريكوستس_كاش_سيسيون_ذاكرة_مؤقتة_ميكسين_ريكويست` | `requests_cache.session.CacheMixin.request` | دالة |
| `ريكوستس_كاش_سيسيون_ذاكرة_مؤقتة_ميكسين_سيند` | `requests_cache.session.CacheMixin.send` | دالة |
| `ريكوستس_كاش_سيسيون_مخزّن_سيسيون` | `requests_cache.session.CachedSession` | دالة |
| `ريكوستس_كاش_موديلس_راو_ريسبونس_مخزّن_HTTP_ريسبونس` | `requests_cache.models.raw_response.CachedHTTPResponse` | دالة |
| `ريكوستس_كاش_موديلس_راو_ريسبونس_مخزّن_HTTP_ريسبونس_اقرأ` | `requests_cache.models.raw_response.CachedHTTPResponse.read` | دالة |
| `ريكوستس_كاش_موديلس_راو_ريسبونس_مخزّن_HTTP_ريسبونس_تدفق` | `requests_cache.models.raw_response.CachedHTTPResponse.stream` | دالة |
| `ريكوستس_كاش_موديلس_راو_ريسبونس_مخزّن_HTTP_ريسبونس_ريسيت` | `requests_cache.models.raw_response.CachedHTTPResponse.reset` | دالة |
| `ريكوستس_كاش_موديلس_راو_ريسبونس_مخزّن_HTTP_ريسبونس_ريليس_كون` | `requests_cache.models.raw_response.CachedHTTPResponse.release_conn` | دالة |
| `ريكوستس_كاش_موديلس_راو_ريسبونس_مخزّن_HTTP_ريسبونس_ضبط_كونتينت` | `requests_cache.models.raw_response.CachedHTTPResponse.set_content` | دالة |
| `ريكوستس_كاش_موديلس_راو_ريسبونس_مخزّن_HTTP_ريسبونس_فروم_ريسبونس` | `requests_cache.models.raw_response.CachedHTTPResponse.from_response` | دالة |
| `ريكوستس_كاش_موديلس_ريسبونس_ضبط_ريسبونس_ديفاولتس` | `requests_cache.models.response.set_response_defaults` | دالة |
| `ريكوستس_كاش_موديلس_ريسبونس_فورمات_تاريخ_ووقت` | `requests_cache.models.response.format_datetime` | دالة |
| `ريكوستس_كاش_موديلس_ريسبونس_فورمات_ملف_حجم` | `requests_cache.models.response.format_file_size` | دالة |
| `ريكوستس_كاش_موديلس_ريسبونس_مخزّن_ريسبونس` | `requests_cache.models.response.CachedResponse` | دالة |
| `ريكوستس_كاش_موديلس_ريسبونس_مخزّن_ريسبونس_ريفاليدات` | `requests_cache.models.response.CachedResponse.revalidate` | دالة |
| `ريكوستس_كاش_موديلس_ريسبونس_مخزّن_ريسبونس_فروم_ريسبونس` | `requests_cache.models.response.CachedResponse.from_response` | دالة |
| `ريكوستس_كاش_موديلس_ريكويست_مخزّن_ريكويست` | `requests_cache.models.request.CachedRequest` | دالة |
| `ريكوستس_كاش_موديلس_ريكويست_مخزّن_ريكويست_انسخ` | `requests_cache.models.request.CachedRequest.copy` | دالة |
| `ريكوستس_كاش_موديلس_ريكويست_مخزّن_ريكويست_بريبار` | `requests_cache.models.request.CachedRequest.prepare` | دالة |
| `ريكوستس_كاش_موديلس_ريكويست_مخزّن_ريكويست_فروم_ريكويست` | `requests_cache.models.request.CachedRequest.from_request` | دالة |
| `ريكوستس_كاش_DO_NOT_CACHE` | `requests_cache.DO_NOT_CACHE` | ثابت |
| `ريكوستس_كاش_NEVER_انتهاء` | `requests_cache.NEVER_EXPIRE` | ثابت |
| `ريكوستس_كاش_TYPE_تشيكينج` | `requests_cache.TYPE_CHECKING` | ثابت |
| `ريكوستس_كاش_باكيندس_سقليت_سقليت_MAX_فاريابل_رقم` | `requests_cache.backends.sqlite.SQLITE_MAX_VARIABLE_NUMBER` | ثابت |
| `ريكوستس_كاش_باكيندس_سقليت_ميموري_URI` | `requests_cache.backends.sqlite.MEMORY_URI` | ثابت |
| `ريكوستس_كاش_بوليسي_DO_NOT_CACHE` | `requests_cache.policy.DO_NOT_CACHE` | ثابت |
| `ريكوستس_كاش_بوليسي_NEVER_انتهاء` | `requests_cache.policy.NEVER_EXPIRE` | ثابت |
| `ريكوستس_كاش_بوليسي_TYPE_تشيكينج` | `requests_cache.policy.TYPE_CHECKING` | ثابت |
| `ريكوستس_كاش_بوليسي_اكتيونس_DO_NOT_CACHE` | `requests_cache.policy.actions.DO_NOT_CACHE` | ثابت |
| `ريكوستس_كاش_بوليسي_اكتيونس_NEVER_انتهاء` | `requests_cache.policy.actions.NEVER_EXPIRE` | ثابت |
| `ريكوستس_كاش_بوليسي_اكتيونس_TYPE_تشيكينج` | `requests_cache.policy.actions.TYPE_CHECKING` | ثابت |
| `ريكوستس_كاش_ذاكرة_مؤقتة_كونترول_DO_NOT_CACHE` | `requests_cache.cache_control.DO_NOT_CACHE` | ثابت |
| `ريكوستس_كاش_ذاكرة_مؤقتة_كونترول_NEVER_انتهاء` | `requests_cache.cache_control.NEVER_EXPIRE` | ثابت |
| `ريكوستس_كاش_ذاكرة_مؤقتة_كونترول_TYPE_تشيكينج` | `requests_cache.cache_control.TYPE_CHECKING` | ثابت |
| `ريكوستس_كاش_ذاكرة_مؤقتة_مفاتيح_MAX_NORM_BODY_SIZE` | `requests_cache.cache_keys.MAX_NORM_BODY_SIZE` | ثابت |
| `ريكوستس_كاش_ذاكرة_مؤقتة_مفاتيح_TYPE_تشيكينج` | `requests_cache.cache_keys.TYPE_CHECKING` | ثابت |
| `ريكوستس_كاش_سيسيون_TYPE_تشيكينج` | `requests_cache.session.TYPE_CHECKING` | ثابت |
| `ريكوستس_كاش_موديلس_ريسبونس_TYPE_تشيكينج` | `requests_cache.models.response.TYPE_CHECKING` | ثابت |
| `ريكوستس_كاش_موديلس_ريسبونس_تاريخ_ووقت_فورمات` | `requests_cache.models.response.DATETIME_FORMAT` | ثابت |
