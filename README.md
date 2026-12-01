# مكتبة jsonpickle للغة APL

تسلسل الكائنات إلى JSON. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jsonpickle`.

## التثبيت

```
عمار مكتبة تحميل jsonpickle
```

أو من داخل مشروعك:

```apl
استورد jsonpickle
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jsonpickle`، فلازم تكون متسطبة:

```
pip install jsonpickle
```

## الكلمات اللي بتضيفها

**197 عنصراً عربياً** (الدوال: 174، الثوابت: 23).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جيسون_بيكل_باكيند_JSON_باكيند` | `jsonpickle.backend.JSONBackend` | دالة |
| `جيسون_بيكل_باكيند_JSON_باكيند_احذف_باكيند` | `jsonpickle.backend.JSONBackend.remove_backend` | دالة |
| `جيسون_بيكل_باكيند_JSON_باكيند_باكيند_ديكود` | `jsonpickle.backend.JSONBackend.backend_decode` | دالة |
| `جيسون_بيكل_باكيند_JSON_باكيند_باكيند_ينكود` | `jsonpickle.backend.JSONBackend.backend_encode` | دالة |
| `جيسون_بيكل_باكيند_JSON_باكيند_حمّل_باكيند` | `jsonpickle.backend.JSONBackend.load_backend` | دالة |
| `جيسون_بيكل_باكيند_JSON_باكيند_دومبس` | `jsonpickle.backend.JSONBackend.dumps` | دالة |
| `جيسون_بيكل_باكيند_JSON_باكيند_ديكود` | `jsonpickle.backend.JSONBackend.decode` | دالة |
| `جيسون_بيكل_باكيند_JSON_باكيند_ضبط_بريفيريد_باكيند` | `jsonpickle.backend.JSONBackend.set_preferred_backend` | دالة |
| `جيسون_بيكل_باكيند_JSON_باكيند_ضبط_ديكودير_خيارات` | `jsonpickle.backend.JSONBackend.set_decoder_options` | دالة |
| `جيسون_بيكل_باكيند_JSON_باكيند_ضبط_ينكودير_خيارات` | `jsonpickle.backend.JSONBackend.set_encoder_options` | دالة |
| `جيسون_بيكل_باكيند_JSON_باكيند_لودس` | `jsonpickle.backend.JSONBackend.loads` | دالة |
| `جيسون_بيكل_باكيند_JSON_باكيند_ينابل_فالثراوغ` | `jsonpickle.backend.JSONBackend.enable_fallthrough` | دالة |
| `جيسون_بيكل_باكيند_JSON_باكيند_ينكود` | `jsonpickle.backend.JSONBackend.encode` | دالة |
| `جيسون_بيكل_بيكلير_بيكلير` | `jsonpickle.pickler.Pickler` | دالة |
| `جيسون_بيكل_بيكلير_بيكلير_ريسيت` | `jsonpickle.pickler.Pickler.reset` | دالة |
| `جيسون_بيكل_بيكلير_بيكلير_سطّح` | `jsonpickle.pickler.Pickler.flatten` | دالة |
| `جيسون_بيكل_بيكلير_ينكود` | `jsonpickle.pickler.encode` | دالة |
| `جيسون_بيكل_تاجس_بد_جلب_سماليست_فريد_سوبسترينجس` | `jsonpickle.tags_pd.get_smallest_unique_substrings` | دالة |
| `جيسون_بيكل_تاجس_بد_جلب_كل_بانداس_دتيب_سترينجس` | `jsonpickle.tags_pd.get_all_pandas_dtype_strings` | دالة |
| `جيسون_بيكل_تاجس_بد_جلب_كل_نومبي_دتيب_سترينجس` | `jsonpickle.tags_pd.get_all_numpy_dtype_strings` | دالة |
| `جيسون_بيكل_تاجس_بد_قسّم_ليتيرس_أرقام_براكيتس` | `jsonpickle.tags_pd.split_letters_numbers_brackets` | دالة |
| `جيسون_بيكل_تاجس_بد_كل_سوبكلاسيس` | `jsonpickle.tags_pd.all_subclasses` | دالة |
| `جيسون_بيكل_كومبات_مكرر` | `jsonpickle.compat.iterator` | دالة |
| `جيسون_بيكل_هاندليرس_UUID_هاندلير` | `jsonpickle.handlers.UUIDHandler` | دالة |
| `جيسون_بيكل_هاندليرس_UUID_هاندلير_ريستور` | `jsonpickle.handlers.UUIDHandler.restore` | دالة |
| `جيسون_بيكل_هاندليرس_UUID_هاندلير_سطّح` | `jsonpickle.handlers.UUIDHandler.flatten` | دالة |
| `جيسون_بيكل_هاندليرس_أساس_هاندلير` | `jsonpickle.handlers.BaseHandler` | دالة |
| `جيسون_بيكل_هاندليرس_أساس_هاندلير_ريستور` | `jsonpickle.handlers.BaseHandler.restore` | دالة |
| `جيسون_بيكل_هاندليرس_أساس_هاندلير_سطّح` | `jsonpickle.handlers.BaseHandler.flatten` | دالة |
| `جيسون_بيكل_هاندليرس_أساس_هاندلير_هاندليس` | `jsonpickle.handlers.BaseHandler.handles` | دالة |
| `جيسون_بيكل_هاندليرس_اري_هاندلير` | `jsonpickle.handlers.ArrayHandler` | دالة |
| `جيسون_بيكل_هاندليرس_اري_هاندلير_ريستور` | `jsonpickle.handlers.ArrayHandler.restore` | دالة |
| `جيسون_بيكل_هاندليرس_اري_هاندلير_سطّح` | `jsonpickle.handlers.ArrayHandler.flatten` | دالة |
| `جيسون_بيكل_هاندليرس_تاريخ_ووقت_هاندلير` | `jsonpickle.handlers.DatetimeHandler` | دالة |
| `جيسون_بيكل_هاندليرس_تاريخ_ووقت_هاندلير_ريستور` | `jsonpickle.handlers.DatetimeHandler.restore` | دالة |
| `جيسون_بيكل_هاندليرس_تاريخ_ووقت_هاندلير_سطّح` | `jsonpickle.handlers.DatetimeHandler.flatten` | دالة |
| `جيسون_بيكل_هاندليرس_ريجيستري` | `jsonpickle.handlers.Registry` | دالة |
| `جيسون_بيكل_هاندليرس_ريجيستري_جلب` | `jsonpickle.handlers.Registry.get` | دالة |
| `جيسون_بيكل_هاندليرس_ريجيستري_ريجيستير` | `jsonpickle.handlers.Registry.register` | دالة |
| `جيسون_بيكل_هاندليرس_ريجيستري_ونريجيستير` | `jsonpickle.handlers.Registry.unregister` | دالة |
| `جيسون_بيكل_هاندليرس_ريجيكس_هاندلير` | `jsonpickle.handlers.RegexHandler` | دالة |
| `جيسون_بيكل_هاندليرس_ريجيكس_هاندلير_ريستور` | `jsonpickle.handlers.RegexHandler.restore` | دالة |
| `جيسون_بيكل_هاندليرس_ريجيكس_هاندلير_سطّح` | `jsonpickle.handlers.RegexHandler.flatten` | دالة |
| `جيسون_بيكل_هاندليرس_قفل_هاندلير` | `jsonpickle.handlers.LockHandler` | دالة |
| `جيسون_بيكل_هاندليرس_قفل_هاندلير_ريستور` | `jsonpickle.handlers.LockHandler.restore` | دالة |
| `جيسون_بيكل_هاندليرس_قفل_هاندلير_سطّح` | `jsonpickle.handlers.LockHandler.flatten` | دالة |
| `جيسون_بيكل_هاندليرس_كلون_فاكتوري` | `jsonpickle.handlers.CloneFactory` | دالة |
| `جيسون_بيكل_هاندليرس_كويوي_هاندلير` | `jsonpickle.handlers.QueueHandler` | دالة |
| `جيسون_بيكل_هاندليرس_كويوي_هاندلير_ريستور` | `jsonpickle.handlers.QueueHandler.restore` | دالة |
| `جيسون_بيكل_هاندليرس_كويوي_هاندلير_سطّح` | `jsonpickle.handlers.QueueHandler.flatten` | دالة |
| `جيسون_بيكل_هاندليرس_نص_IO_هاندلير` | `jsonpickle.handlers.TextIOHandler` | دالة |
| `جيسون_بيكل_هاندليرس_نص_IO_هاندلير_ريستور` | `jsonpickle.handlers.TextIOHandler.restore` | دالة |
| `جيسون_بيكل_هاندليرس_نص_IO_هاندلير_سطّح` | `jsonpickle.handlers.TextIOHandler.flatten` | دالة |
| `جيسون_بيكل_وتيل_ب_64_ديكود` | `jsonpickle.util.b64decode` | دالة |
| `جيسون_بيكل_وتيل_ب_64_ينكود` | `jsonpickle.util.b64encode` | دالة |
| `جيسون_بيكل_وتيل_ب_85_ديكود` | `jsonpickle.util.b85decode` | دالة |
| `جيسون_بيكل_وتيل_ب_85_ينكود` | `jsonpickle.util.b85encode` | دالة |
| `جيسون_بيكل_وتيل_ترانسلات_مودول_اسم` | `jsonpickle.util.translate_module_name` | دالة |
| `جيسون_بيكل_وتيل_عناصر` | `jsonpickle.util.items` | دالة |
| `جيسون_بيكل_وتيل_هل_بايتات` | `jsonpickle.util.is_bytes` | دالة |
| `جيسون_بيكل_وتيل_هل_بريميتيف` | `jsonpickle.util.is_primitive` | دالة |
| `جيسون_بيكل_وتيل_هل_بيكلابل` | `jsonpickle.util.is_picklable` | دالة |
| `جيسون_بيكل_وتيل_هل_تسلسل` | `jsonpickle.util.is_sequence` | دالة |
| `جيسون_بيكل_وتيل_هل_تسلسل_سوبكلاس` | `jsonpickle.util.is_sequence_subclass` | دالة |
| `جيسون_بيكل_وتيل_هل_ديكتيوناري` | `jsonpickle.util.is_dictionary` | دالة |
| `جيسون_بيكل_وتيل_هل_ديكتيوناري_سوبكلاس` | `jsonpickle.util.is_dictionary_subclass` | دالة |
| `جيسون_بيكل_وتيل_هل_ريدوسيبل` | `jsonpickle.util.is_reducible` | دالة |
| `جيسون_بيكل_وتيل_هل_ريدوسيبل_تسلسل_سوبكلاس` | `jsonpickle.util.is_reducible_sequence_subclass` | دالة |
| `جيسون_بيكل_وتيل_هل_ريدونلي` | `jsonpickle.util.is_readonly` | دالة |
| `جيسون_بيكل_وتيل_هل_سيثون_فونكتيون` | `jsonpickle.util.is_cython_function` | دالة |
| `جيسون_بيكل_وتيل_هل_صف` | `jsonpickle.util.is_tuple` | دالة |
| `جيسون_بيكل_وتيل_هل_ضبط` | `jsonpickle.util.is_set` | دالة |
| `جيسون_بيكل_وتيل_هل_فونكتيون` | `jsonpickle.util.is_function` | دالة |
| `جيسون_بيكل_وتيل_هل_قائمة` | `jsonpickle.util.is_list` | دالة |
| `جيسون_بيكل_وتيل_هل_قائمة_ليك` | `jsonpickle.util.is_list_like` | دالة |
| `جيسون_بيكل_وتيل_هل_كوليكتيونس` | `jsonpickle.util.is_collections` | دالة |
| `جيسون_بيكل_وتيل_هل_مكرر` | `jsonpickle.util.is_iterator` | دالة |
| `جيسون_بيكل_وتيل_هل_مودول` | `jsonpickle.util.is_module` | دالة |
| `جيسون_بيكل_وتيل_هل_مودول_فونكتيون` | `jsonpickle.util.is_module_function` | دالة |
| `جيسون_بيكل_وتيل_هل_نوت_كلاس` | `jsonpickle.util.is_not_class` | دالة |
| `جيسون_بيكل_وتيل_هل_نوع` | `jsonpickle.util.is_type` | دالة |
| `جيسون_بيكل_وتيل_هل_نونكومبليكس` | `jsonpickle.util.is_noncomplex` | دالة |
| `جيسون_بيكل_وتيل_هل_وبجيكت` | `jsonpickle.util.is_object` | دالة |
| `جيسون_بيكل_وتيل_هل_ونيكود` | `jsonpickle.util.is_unicode` | دالة |
| `جيسون_بيكل_وتيل_هل_ينستاليد` | `jsonpickle.util.is_installed` | دالة |
| `جيسون_بيكل_وتيل_هل_ينوم` | `jsonpickle.util.is_enum` | دالة |
| `جيسون_بيكل_وتيل_ونترانسلات_مودول_اسم` | `jsonpickle.util.untranslate_module_name` | دالة |
| `جيسون_بيكل_وتيل_يتيمجيتير` | `jsonpickle.util.itemgetter` | دالة |
| `جيسون_بيكل_وتيل_يمبورتابل_اسم` | `jsonpickle.util.importable_name` | دالة |
| `جيسون_بيكل_وتيل_يملك_ريدوك` | `jsonpickle.util.has_reduce` | دالة |
| `جيسون_بيكل_وتيل_يملك_ميثود` | `jsonpickle.util.has_method` | دالة |
| `جيسون_بيكل_وتيل_ين_سلوتس` | `jsonpickle.util.in_slots` | دالة |
| `جيسون_بيكل_وتيل_ين_قاموس` | `jsonpickle.util.in_dict` | دالة |
| `جيسون_بيكل_ونبيكلير_جيتارجس` | `jsonpickle.unpickler.getargs` | دالة |
| `جيسون_بيكل_ونبيكلير_ديكود` | `jsonpickle.unpickler.decode` | دالة |
| `جيسون_بيكل_ونبيكلير_لودريبر` | `jsonpickle.unpickler.loadrepr` | دالة |
| `جيسون_بيكل_ونبيكلير_لودكلاس` | `jsonpickle.unpickler.loadclass` | دالة |
| `جيسون_بيكل_ونبيكلير_ماك_بلانك_كلاسيك` | `jsonpickle.unpickler.make_blank_classic` | دالة |
| `جيسون_بيكل_ونبيكلير_ونبيكلير` | `jsonpickle.unpickler.Unpickler` | دالة |
| `جيسون_بيكل_ونبيكلير_ونبيكلير_ريجيستير_كلاسيس` | `jsonpickle.unpickler.Unpickler.register_classes` | دالة |
| `جيسون_بيكل_ونبيكلير_ونبيكلير_ريستور` | `jsonpickle.unpickler.Unpickler.restore` | دالة |
| `جيسون_بيكل_ونبيكلير_ونبيكلير_ريسيت` | `jsonpickle.unpickler.Unpickler.reset` | دالة |
| `جيسون_بيكل_ونبيكلير_يملك_تاج` | `jsonpickle.unpickler.has_tag` | دالة |
| `جيسون_بيكل_ونبيكلير_يملك_تاج_قاموس` | `jsonpickle.unpickler.has_tag_dict` | دالة |
| `جيسون_بيكل_يرورس_كلاس_نوت_فاوند_خطأ` | `jsonpickle.errors.ClassNotFoundError` | دالة |
| `جيسون_بيكل_يكست_بانداس_بانداس_بروسيسور` | `jsonpickle.ext.pandas.PandasProcessor` | دالة |
| `جيسون_بيكل_يكست_بانداس_بانداس_بروسيسور_ريستور_بانداس` | `jsonpickle.ext.pandas.PandasProcessor.restore_pandas` | دالة |
| `جيسون_بيكل_يكست_بانداس_بانداس_بروسيسور_سطّح_بانداس` | `jsonpickle.ext.pandas.PandasProcessor.flatten_pandas` | دالة |
| `جيسون_بيكل_يكست_بانداس_بانداس_بيريود_فهرس_هاندلير` | `jsonpickle.ext.pandas.PandasPeriodIndexHandler` | دالة |
| `جيسون_بيكل_يكست_بانداس_بانداس_بيريود_هاندلير` | `jsonpickle.ext.pandas.PandasPeriodHandler` | دالة |
| `جيسون_بيكل_يكست_بانداس_بانداس_بيريود_هاندلير_ريستور` | `jsonpickle.ext.pandas.PandasPeriodHandler.restore` | دالة |
| `جيسون_بيكل_يكست_بانداس_بانداس_بيريود_هاندلير_سطّح` | `jsonpickle.ext.pandas.PandasPeriodHandler.flatten` | دالة |
| `جيسون_بيكل_يكست_بانداس_بانداس_تيميستامب_هاندلير` | `jsonpickle.ext.pandas.PandasTimestampHandler` | دالة |
| `جيسون_بيكل_يكست_بانداس_بانداس_تيميستامب_هاندلير_ريستور` | `jsonpickle.ext.pandas.PandasTimestampHandler.restore` | دالة |
| `جيسون_بيكل_يكست_بانداس_بانداس_تيميستامب_هاندلير_سطّح` | `jsonpickle.ext.pandas.PandasTimestampHandler.flatten` | دالة |
| `جيسون_بيكل_يكست_بانداس_بانداس_دف_هاندلير` | `jsonpickle.ext.pandas.PandasDfHandler` | دالة |
| `جيسون_بيكل_يكست_بانداس_بانداس_دف_هاندلير_ريستور` | `jsonpickle.ext.pandas.PandasDfHandler.restore` | دالة |
| `جيسون_بيكل_يكست_بانداس_بانداس_دف_هاندلير_ريستور_ف_3_3` | `jsonpickle.ext.pandas.PandasDfHandler.restore_v3_3` | دالة |
| `جيسون_بيكل_يكست_بانداس_بانداس_دف_هاندلير_سطّح` | `jsonpickle.ext.pandas.PandasDfHandler.flatten` | دالة |
| `جيسون_بيكل_يكست_بانداس_بانداس_سيريس_هاندلير` | `jsonpickle.ext.pandas.PandasSeriesHandler` | دالة |
| `جيسون_بيكل_يكست_بانداس_بانداس_سيريس_هاندلير_ريستور` | `jsonpickle.ext.pandas.PandasSeriesHandler.restore` | دالة |
| `جيسون_بيكل_يكست_بانداس_بانداس_سيريس_هاندلير_سطّح` | `jsonpickle.ext.pandas.PandasSeriesHandler.flatten` | دالة |
| `جيسون_بيكل_يكست_بانداس_بانداس_فهرس_هاندلير` | `jsonpickle.ext.pandas.PandasIndexHandler` | دالة |
| `جيسون_بيكل_يكست_بانداس_بانداس_فهرس_هاندلير_اسم_بوندلير` | `jsonpickle.ext.pandas.PandasIndexHandler.name_bundler` | دالة |
| `جيسون_بيكل_يكست_بانداس_بانداس_فهرس_هاندلير_ريستور` | `jsonpickle.ext.pandas.PandasIndexHandler.restore` | دالة |
| `جيسون_بيكل_يكست_بانداس_بانداس_فهرس_هاندلير_سطّح` | `jsonpickle.ext.pandas.PandasIndexHandler.flatten` | دالة |
| `جيسون_بيكل_يكست_بانداس_بانداس_مولتي_فهرس_هاندلير` | `jsonpickle.ext.pandas.PandasMultiIndexHandler` | دالة |
| `جيسون_بيكل_يكست_بانداس_بانداس_مولتي_فهرس_هاندلير_اسم_بوندلير` | `jsonpickle.ext.pandas.PandasMultiIndexHandler.name_bundler` | دالة |
| `جيسون_بيكل_يكست_بانداس_بانداس_ينتيرفال_هاندلير` | `jsonpickle.ext.pandas.PandasIntervalHandler` | دالة |
| `جيسون_بيكل_يكست_بانداس_بانداس_ينتيرفال_هاندلير_ريستور` | `jsonpickle.ext.pandas.PandasIntervalHandler.restore` | دالة |
| `جيسون_بيكل_يكست_بانداس_بانداس_ينتيرفال_هاندلير_سطّح` | `jsonpickle.ext.pandas.PandasIntervalHandler.flatten` | دالة |
| `جيسون_بيكل_يكست_بانداس_بد_ديكود` | `jsonpickle.ext.pandas.pd_decode` | دالة |
| `جيسون_بيكل_يكست_بانداس_بد_ينكود` | `jsonpickle.ext.pandas.pd_encode` | دالة |
| `جيسون_بيكل_يكست_بانداس_رل_ديكود` | `jsonpickle.ext.pandas.rle_decode` | دالة |
| `جيسون_بيكل_يكست_بانداس_رل_ينكود` | `jsonpickle.ext.pandas.rle_encode` | دالة |
| `جيسون_بيكل_يكست_بانداس_ريجيستير_هاندليرس` | `jsonpickle.ext.pandas.register_handlers` | دالة |
| `جيسون_بيكل_يكست_بانداس_ماك_اقرأ_كسف_بارامس` | `jsonpickle.ext.pandas.make_read_csv_params` | دالة |
| `جيسون_بيكل_يكست_بانداس_ونريجيستير_هاندليرس` | `jsonpickle.ext.pandas.unregister_handlers` | دالة |
| `جيسون_بيكل_يكست_جمبي_جمبي_MPZ_هاندلير` | `jsonpickle.ext.gmpy.GmpyMPZHandler` | دالة |
| `جيسون_بيكل_يكست_جمبي_جمبي_MPZ_هاندلير_ريستور` | `jsonpickle.ext.gmpy.GmpyMPZHandler.restore` | دالة |
| `جيسون_بيكل_يكست_جمبي_جمبي_MPZ_هاندلير_سطّح` | `jsonpickle.ext.gmpy.GmpyMPZHandler.flatten` | دالة |
| `جيسون_بيكل_يكست_جمبي_ريجيستير_هاندليرس` | `jsonpickle.ext.gmpy.register_handlers` | دالة |
| `جيسون_بيكل_يكست_جمبي_ونريجيستير_هاندليرس` | `jsonpickle.ext.gmpy.unregister_handlers` | دالة |
| `جيسون_بيكل_يكست_نومبي_جلب_بيتيوردير` | `jsonpickle.ext.numpy.get_byteorder` | دالة |
| `جيسون_بيكل_يكست_نومبي_ريجيستير_هاندليرس` | `jsonpickle.ext.numpy.register_handlers` | دالة |
| `جيسون_بيكل_يكست_نومبي_نومبي_D_نوع_هاندلير` | `jsonpickle.ext.numpy.NumpyDTypeHandler` | دالة |
| `جيسون_بيكل_يكست_نومبي_نومبي_D_نوع_هاندلير_ريستور` | `jsonpickle.ext.numpy.NumpyDTypeHandler.restore` | دالة |
| `جيسون_بيكل_يكست_نومبي_نومبي_D_نوع_هاندلير_سطّح` | `jsonpickle.ext.numpy.NumpyDTypeHandler.flatten` | دالة |
| `جيسون_بيكل_يكست_نومبي_نومبي_ND_اري_هاندلير` | `jsonpickle.ext.numpy.NumpyNDArrayHandler` | دالة |
| `جيسون_بيكل_يكست_نومبي_نومبي_ND_اري_هاندلير_بيناري` | `jsonpickle.ext.numpy.NumpyNDArrayHandlerBinary` | دالة |
| `جيسون_بيكل_يكست_نومبي_نومبي_ND_اري_هاندلير_بيناري_ريستور` | `jsonpickle.ext.numpy.NumpyNDArrayHandlerBinary.restore` | دالة |
| `جيسون_بيكل_يكست_نومبي_نومبي_ND_اري_هاندلير_بيناري_ريستور_بيتيوردير` | `jsonpickle.ext.numpy.NumpyNDArrayHandlerBinary.restore_byteorder` | دالة |
| `جيسون_بيكل_يكست_نومبي_نومبي_ND_اري_هاندلير_بيناري_سطّح` | `jsonpickle.ext.numpy.NumpyNDArrayHandlerBinary.flatten` | دالة |
| `جيسون_بيكل_يكست_نومبي_نومبي_ND_اري_هاندلير_بيناري_سطّح_بيتيوردير` | `jsonpickle.ext.numpy.NumpyNDArrayHandlerBinary.flatten_byteorder` | دالة |
| `جيسون_بيكل_يكست_نومبي_نومبي_ND_اري_هاندلير_ريستور` | `jsonpickle.ext.numpy.NumpyNDArrayHandler.restore` | دالة |
| `جيسون_بيكل_يكست_نومبي_نومبي_ND_اري_هاندلير_ريستور_أعلام` | `jsonpickle.ext.numpy.NumpyNDArrayHandler.restore_flags` | دالة |
| `جيسون_بيكل_يكست_نومبي_نومبي_ND_اري_هاندلير_سطّح` | `jsonpickle.ext.numpy.NumpyNDArrayHandler.flatten` | دالة |
| `جيسون_بيكل_يكست_نومبي_نومبي_ND_اري_هاندلير_سطّح_أعلام` | `jsonpickle.ext.numpy.NumpyNDArrayHandler.flatten_flags` | دالة |
| `جيسون_بيكل_يكست_نومبي_نومبي_ND_اري_هاندلير_عرض` | `jsonpickle.ext.numpy.NumpyNDArrayHandlerView` | دالة |
| `جيسون_بيكل_يكست_نومبي_نومبي_ND_اري_هاندلير_عرض_ريستور` | `jsonpickle.ext.numpy.NumpyNDArrayHandlerView.restore` | دالة |
| `جيسون_بيكل_يكست_نومبي_نومبي_ND_اري_هاندلير_عرض_سطّح` | `jsonpickle.ext.numpy.NumpyNDArrayHandlerView.flatten` | دالة |
| `جيسون_بيكل_يكست_نومبي_نومبي_أساس_هاندلير` | `jsonpickle.ext.numpy.NumpyBaseHandler` | دالة |
| `جيسون_بيكل_يكست_نومبي_نومبي_أساس_هاندلير_ريستور_دتيب` | `jsonpickle.ext.numpy.NumpyBaseHandler.restore_dtype` | دالة |
| `جيسون_بيكل_يكست_نومبي_نومبي_أساس_هاندلير_سطّح_دتيب` | `jsonpickle.ext.numpy.NumpyBaseHandler.flatten_dtype` | دالة |
| `جيسون_بيكل_يكست_نومبي_نومبي_تاريخ_ووقت_هاندلير` | `jsonpickle.ext.numpy.NumpyDatetimeHandler` | دالة |
| `جيسون_بيكل_يكست_نومبي_نومبي_تاريخ_ووقت_هاندلير_ريستور` | `jsonpickle.ext.numpy.NumpyDatetimeHandler.restore` | دالة |
| `جيسون_بيكل_يكست_نومبي_نومبي_جينيريك_هاندلير` | `jsonpickle.ext.numpy.NumpyGenericHandler` | دالة |
| `جيسون_بيكل_يكست_نومبي_نومبي_جينيريك_هاندلير_ريستور` | `jsonpickle.ext.numpy.NumpyGenericHandler.restore` | دالة |
| `جيسون_بيكل_يكست_نومبي_نومبي_جينيريك_هاندلير_سطّح` | `jsonpickle.ext.numpy.NumpyGenericHandler.flatten` | دالة |
| `جيسون_بيكل_يكست_نومبي_ونبيكليبل_نومبي_جينيريك_هاندلير` | `jsonpickle.ext.numpy.UnpickleableNumpyGenericHandler` | دالة |
| `جيسون_بيكل_يكست_نومبي_ونبيكليبل_نومبي_جينيريك_هاندلير_ريستور` | `jsonpickle.ext.numpy.UnpickleableNumpyGenericHandler.restore` | دالة |
| `جيسون_بيكل_يكست_نومبي_ونبيكليبل_نومبي_جينيريك_هاندلير_سطّح` | `jsonpickle.ext.numpy.UnpickleableNumpyGenericHandler.flatten` | دالة |
| `جيسون_بيكل_يكست_نومبي_ونريجيستير_هاندليرس` | `jsonpickle.ext.numpy.unregister_handlers` | دالة |
| `جيسون_بيكل_يكست_يامل_ريجيستير` | `jsonpickle.ext.yaml.register` | دالة |
| `جيسون_بيكل_تاجس_B64` | `jsonpickle.tags.B64` | ثابت |
| `جيسون_بيكل_تاجس_B85` | `jsonpickle.tags.B85` | ثابت |
| `جيسون_بيكل_تاجس_BYTES` | `jsonpickle.tags.BYTES` | ثابت |
| `جيسون_بيكل_تاجس_ID` | `jsonpickle.tags.ID` | ثابت |
| `جيسون_بيكل_تاجس_JSON_KEY` | `jsonpickle.tags.JSON_KEY` | ثابت |
| `جيسون_بيكل_تاجس_REF` | `jsonpickle.tags.REF` | ثابت |
| `جيسون_بيكل_تاجس_REPR` | `jsonpickle.tags.REPR` | ثابت |
| `جيسون_بيكل_تاجس_SEQ` | `jsonpickle.tags.SEQ` | ثابت |
| `جيسون_بيكل_تاجس_SET` | `jsonpickle.tags.SET` | ثابت |
| `جيسون_بيكل_تاجس_STATE` | `jsonpickle.tags.STATE` | ثابت |
| `جيسون_بيكل_تاجس_TUPLE` | `jsonpickle.tags.TUPLE` | ثابت |
| `جيسون_بيكل_تاجس_TYPE` | `jsonpickle.tags.TYPE` | ثابت |
| `جيسون_بيكل_تاجس_بروبيرتي` | `jsonpickle.tags.PROPERTY` | ثابت |
| `جيسون_بيكل_تاجس_ريدوك` | `jsonpickle.tags.REDUCE` | ثابت |
| `جيسون_بيكل_تاجس_فونكتيون` | `jsonpickle.tags.FUNCTION` | ثابت |
| `جيسون_بيكل_تاجس_مكرر` | `jsonpickle.tags.ITERATOR` | ثابت |
| `جيسون_بيكل_تاجس_مودول` | `jsonpickle.tags.MODULE` | ثابت |
| `جيسون_بيكل_تاجس_نيوارجس` | `jsonpickle.tags.NEWARGS` | ثابت |
| `جيسون_بيكل_تاجس_نيوارجسيكس` | `jsonpickle.tags.NEWARGSEX` | ثابت |
| `جيسون_بيكل_تاجس_نيوبج` | `jsonpickle.tags.NEWOBJ` | ثابت |
| `جيسون_بيكل_تاجس_وبجيكت` | `jsonpickle.tags.OBJECT` | ثابت |
| `جيسون_بيكل_تاجس_ينيتارجس` | `jsonpickle.tags.INITARGS` | ثابت |
| `جيسون_بيكل_كومبات_PY_MAJOR` | `jsonpickle.compat.PY_MAJOR` | ثابت |
