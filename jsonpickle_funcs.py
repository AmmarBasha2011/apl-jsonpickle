"""مولّد تلقائياً — مكتبة jsonpickle لـ APL.

تسلسل الكائنات إلى JSON.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jsonpickle، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSONPICKLE_FUNCS = {
    "جيسون_بيكل_باكيند_JSON_باكيند": "jsonpickle.backend.JSONBackend",
    "جيسون_بيكل_باكيند_JSON_باكيند_احذف_باكيند": "jsonpickle.backend.JSONBackend.remove_backend",
    "جيسون_بيكل_باكيند_JSON_باكيند_باكيند_ديكود": "jsonpickle.backend.JSONBackend.backend_decode",
    "جيسون_بيكل_باكيند_JSON_باكيند_باكيند_ينكود": "jsonpickle.backend.JSONBackend.backend_encode",
    "جيسون_بيكل_باكيند_JSON_باكيند_حمّل_باكيند": "jsonpickle.backend.JSONBackend.load_backend",
    "جيسون_بيكل_باكيند_JSON_باكيند_دومبس": "jsonpickle.backend.JSONBackend.dumps",
    "جيسون_بيكل_باكيند_JSON_باكيند_ديكود": "jsonpickle.backend.JSONBackend.decode",
    "جيسون_بيكل_باكيند_JSON_باكيند_ضبط_بريفيريد_باكيند": "jsonpickle.backend.JSONBackend.set_preferred_backend",
    "جيسون_بيكل_باكيند_JSON_باكيند_ضبط_ديكودير_خيارات": "jsonpickle.backend.JSONBackend.set_decoder_options",
    "جيسون_بيكل_باكيند_JSON_باكيند_ضبط_ينكودير_خيارات": "jsonpickle.backend.JSONBackend.set_encoder_options",
    "جيسون_بيكل_باكيند_JSON_باكيند_لودس": "jsonpickle.backend.JSONBackend.loads",
    "جيسون_بيكل_باكيند_JSON_باكيند_ينابل_فالثراوغ": "jsonpickle.backend.JSONBackend.enable_fallthrough",
    "جيسون_بيكل_باكيند_JSON_باكيند_ينكود": "jsonpickle.backend.JSONBackend.encode",
    "جيسون_بيكل_بيكلير_بيكلير": "jsonpickle.pickler.Pickler",
    "جيسون_بيكل_بيكلير_بيكلير_ريسيت": "jsonpickle.pickler.Pickler.reset",
    "جيسون_بيكل_بيكلير_بيكلير_سطّح": "jsonpickle.pickler.Pickler.flatten",
    "جيسون_بيكل_بيكلير_ينكود": "jsonpickle.pickler.encode",
    "جيسون_بيكل_تاجس_بد_جلب_سماليست_فريد_سوبسترينجس": "jsonpickle.tags_pd.get_smallest_unique_substrings",
    "جيسون_بيكل_تاجس_بد_جلب_كل_بانداس_دتيب_سترينجس": "jsonpickle.tags_pd.get_all_pandas_dtype_strings",
    "جيسون_بيكل_تاجس_بد_جلب_كل_نومبي_دتيب_سترينجس": "jsonpickle.tags_pd.get_all_numpy_dtype_strings",
    "جيسون_بيكل_تاجس_بد_قسّم_ليتيرس_أرقام_براكيتس": "jsonpickle.tags_pd.split_letters_numbers_brackets",
    "جيسون_بيكل_تاجس_بد_كل_سوبكلاسيس": "jsonpickle.tags_pd.all_subclasses",
    "جيسون_بيكل_كومبات_مكرر": "jsonpickle.compat.iterator",
    "جيسون_بيكل_هاندليرس_UUID_هاندلير": "jsonpickle.handlers.UUIDHandler",
    "جيسون_بيكل_هاندليرس_UUID_هاندلير_ريستور": "jsonpickle.handlers.UUIDHandler.restore",
    "جيسون_بيكل_هاندليرس_UUID_هاندلير_سطّح": "jsonpickle.handlers.UUIDHandler.flatten",
    "جيسون_بيكل_هاندليرس_أساس_هاندلير": "jsonpickle.handlers.BaseHandler",
    "جيسون_بيكل_هاندليرس_أساس_هاندلير_ريستور": "jsonpickle.handlers.BaseHandler.restore",
    "جيسون_بيكل_هاندليرس_أساس_هاندلير_سطّح": "jsonpickle.handlers.BaseHandler.flatten",
    "جيسون_بيكل_هاندليرس_أساس_هاندلير_هاندليس": "jsonpickle.handlers.BaseHandler.handles",
    "جيسون_بيكل_هاندليرس_اري_هاندلير": "jsonpickle.handlers.ArrayHandler",
    "جيسون_بيكل_هاندليرس_اري_هاندلير_ريستور": "jsonpickle.handlers.ArrayHandler.restore",
    "جيسون_بيكل_هاندليرس_اري_هاندلير_سطّح": "jsonpickle.handlers.ArrayHandler.flatten",
    "جيسون_بيكل_هاندليرس_تاريخ_ووقت_هاندلير": "jsonpickle.handlers.DatetimeHandler",
    "جيسون_بيكل_هاندليرس_تاريخ_ووقت_هاندلير_ريستور": "jsonpickle.handlers.DatetimeHandler.restore",
    "جيسون_بيكل_هاندليرس_تاريخ_ووقت_هاندلير_سطّح": "jsonpickle.handlers.DatetimeHandler.flatten",
    "جيسون_بيكل_هاندليرس_ريجيستري": "jsonpickle.handlers.Registry",
    "جيسون_بيكل_هاندليرس_ريجيستري_جلب": "jsonpickle.handlers.Registry.get",
    "جيسون_بيكل_هاندليرس_ريجيستري_ريجيستير": "jsonpickle.handlers.Registry.register",
    "جيسون_بيكل_هاندليرس_ريجيستري_ونريجيستير": "jsonpickle.handlers.Registry.unregister",
    "جيسون_بيكل_هاندليرس_ريجيكس_هاندلير": "jsonpickle.handlers.RegexHandler",
    "جيسون_بيكل_هاندليرس_ريجيكس_هاندلير_ريستور": "jsonpickle.handlers.RegexHandler.restore",
    "جيسون_بيكل_هاندليرس_ريجيكس_هاندلير_سطّح": "jsonpickle.handlers.RegexHandler.flatten",
    "جيسون_بيكل_هاندليرس_قفل_هاندلير": "jsonpickle.handlers.LockHandler",
    "جيسون_بيكل_هاندليرس_قفل_هاندلير_ريستور": "jsonpickle.handlers.LockHandler.restore",
    "جيسون_بيكل_هاندليرس_قفل_هاندلير_سطّح": "jsonpickle.handlers.LockHandler.flatten",
    "جيسون_بيكل_هاندليرس_كلون_فاكتوري": "jsonpickle.handlers.CloneFactory",
    "جيسون_بيكل_هاندليرس_كويوي_هاندلير": "jsonpickle.handlers.QueueHandler",
    "جيسون_بيكل_هاندليرس_كويوي_هاندلير_ريستور": "jsonpickle.handlers.QueueHandler.restore",
    "جيسون_بيكل_هاندليرس_كويوي_هاندلير_سطّح": "jsonpickle.handlers.QueueHandler.flatten",
    "جيسون_بيكل_هاندليرس_نص_IO_هاندلير": "jsonpickle.handlers.TextIOHandler",
    "جيسون_بيكل_هاندليرس_نص_IO_هاندلير_ريستور": "jsonpickle.handlers.TextIOHandler.restore",
    "جيسون_بيكل_هاندليرس_نص_IO_هاندلير_سطّح": "jsonpickle.handlers.TextIOHandler.flatten",
    "جيسون_بيكل_وتيل_ب_64_ديكود": "jsonpickle.util.b64decode",
    "جيسون_بيكل_وتيل_ب_64_ينكود": "jsonpickle.util.b64encode",
    "جيسون_بيكل_وتيل_ب_85_ديكود": "jsonpickle.util.b85decode",
    "جيسون_بيكل_وتيل_ب_85_ينكود": "jsonpickle.util.b85encode",
    "جيسون_بيكل_وتيل_ترانسلات_مودول_اسم": "jsonpickle.util.translate_module_name",
    "جيسون_بيكل_وتيل_عناصر": "jsonpickle.util.items",
    "جيسون_بيكل_وتيل_هل_بايتات": "jsonpickle.util.is_bytes",
    "جيسون_بيكل_وتيل_هل_بريميتيف": "jsonpickle.util.is_primitive",
    "جيسون_بيكل_وتيل_هل_بيكلابل": "jsonpickle.util.is_picklable",
    "جيسون_بيكل_وتيل_هل_تسلسل": "jsonpickle.util.is_sequence",
    "جيسون_بيكل_وتيل_هل_تسلسل_سوبكلاس": "jsonpickle.util.is_sequence_subclass",
    "جيسون_بيكل_وتيل_هل_ديكتيوناري": "jsonpickle.util.is_dictionary",
    "جيسون_بيكل_وتيل_هل_ديكتيوناري_سوبكلاس": "jsonpickle.util.is_dictionary_subclass",
    "جيسون_بيكل_وتيل_هل_ريدوسيبل": "jsonpickle.util.is_reducible",
    "جيسون_بيكل_وتيل_هل_ريدوسيبل_تسلسل_سوبكلاس": "jsonpickle.util.is_reducible_sequence_subclass",
    "جيسون_بيكل_وتيل_هل_ريدونلي": "jsonpickle.util.is_readonly",
    "جيسون_بيكل_وتيل_هل_سيثون_فونكتيون": "jsonpickle.util.is_cython_function",
    "جيسون_بيكل_وتيل_هل_صف": "jsonpickle.util.is_tuple",
    "جيسون_بيكل_وتيل_هل_ضبط": "jsonpickle.util.is_set",
    "جيسون_بيكل_وتيل_هل_فونكتيون": "jsonpickle.util.is_function",
    "جيسون_بيكل_وتيل_هل_قائمة": "jsonpickle.util.is_list",
    "جيسون_بيكل_وتيل_هل_قائمة_ليك": "jsonpickle.util.is_list_like",
    "جيسون_بيكل_وتيل_هل_كوليكتيونس": "jsonpickle.util.is_collections",
    "جيسون_بيكل_وتيل_هل_مكرر": "jsonpickle.util.is_iterator",
    "جيسون_بيكل_وتيل_هل_مودول": "jsonpickle.util.is_module",
    "جيسون_بيكل_وتيل_هل_مودول_فونكتيون": "jsonpickle.util.is_module_function",
    "جيسون_بيكل_وتيل_هل_نوت_كلاس": "jsonpickle.util.is_not_class",
    "جيسون_بيكل_وتيل_هل_نوع": "jsonpickle.util.is_type",
    "جيسون_بيكل_وتيل_هل_نونكومبليكس": "jsonpickle.util.is_noncomplex",
    "جيسون_بيكل_وتيل_هل_وبجيكت": "jsonpickle.util.is_object",
    "جيسون_بيكل_وتيل_هل_ونيكود": "jsonpickle.util.is_unicode",
    "جيسون_بيكل_وتيل_هل_ينستاليد": "jsonpickle.util.is_installed",
    "جيسون_بيكل_وتيل_هل_ينوم": "jsonpickle.util.is_enum",
    "جيسون_بيكل_وتيل_ونترانسلات_مودول_اسم": "jsonpickle.util.untranslate_module_name",
    "جيسون_بيكل_وتيل_يتيمجيتير": "jsonpickle.util.itemgetter",
    "جيسون_بيكل_وتيل_يمبورتابل_اسم": "jsonpickle.util.importable_name",
    "جيسون_بيكل_وتيل_يملك_ريدوك": "jsonpickle.util.has_reduce",
    "جيسون_بيكل_وتيل_يملك_ميثود": "jsonpickle.util.has_method",
    "جيسون_بيكل_وتيل_ين_سلوتس": "jsonpickle.util.in_slots",
    "جيسون_بيكل_وتيل_ين_قاموس": "jsonpickle.util.in_dict",
    "جيسون_بيكل_ونبيكلير_جيتارجس": "jsonpickle.unpickler.getargs",
    "جيسون_بيكل_ونبيكلير_ديكود": "jsonpickle.unpickler.decode",
    "جيسون_بيكل_ونبيكلير_لودريبر": "jsonpickle.unpickler.loadrepr",
    "جيسون_بيكل_ونبيكلير_لودكلاس": "jsonpickle.unpickler.loadclass",
    "جيسون_بيكل_ونبيكلير_ماك_بلانك_كلاسيك": "jsonpickle.unpickler.make_blank_classic",
    "جيسون_بيكل_ونبيكلير_ونبيكلير": "jsonpickle.unpickler.Unpickler",
    "جيسون_بيكل_ونبيكلير_ونبيكلير_ريجيستير_كلاسيس": "jsonpickle.unpickler.Unpickler.register_classes",
    "جيسون_بيكل_ونبيكلير_ونبيكلير_ريستور": "jsonpickle.unpickler.Unpickler.restore",
    "جيسون_بيكل_ونبيكلير_ونبيكلير_ريسيت": "jsonpickle.unpickler.Unpickler.reset",
    "جيسون_بيكل_ونبيكلير_يملك_تاج": "jsonpickle.unpickler.has_tag",
    "جيسون_بيكل_ونبيكلير_يملك_تاج_قاموس": "jsonpickle.unpickler.has_tag_dict",
    "جيسون_بيكل_يرورس_كلاس_نوت_فاوند_خطأ": "jsonpickle.errors.ClassNotFoundError",
    "جيسون_بيكل_يكست_بانداس_بانداس_بروسيسور": "jsonpickle.ext.pandas.PandasProcessor",
    "جيسون_بيكل_يكست_بانداس_بانداس_بروسيسور_ريستور_بانداس": "jsonpickle.ext.pandas.PandasProcessor.restore_pandas",
    "جيسون_بيكل_يكست_بانداس_بانداس_بروسيسور_سطّح_بانداس": "jsonpickle.ext.pandas.PandasProcessor.flatten_pandas",
    "جيسون_بيكل_يكست_بانداس_بانداس_بيريود_فهرس_هاندلير": "jsonpickle.ext.pandas.PandasPeriodIndexHandler",
    "جيسون_بيكل_يكست_بانداس_بانداس_بيريود_هاندلير": "jsonpickle.ext.pandas.PandasPeriodHandler",
    "جيسون_بيكل_يكست_بانداس_بانداس_بيريود_هاندلير_ريستور": "jsonpickle.ext.pandas.PandasPeriodHandler.restore",
    "جيسون_بيكل_يكست_بانداس_بانداس_بيريود_هاندلير_سطّح": "jsonpickle.ext.pandas.PandasPeriodHandler.flatten",
    "جيسون_بيكل_يكست_بانداس_بانداس_تيميستامب_هاندلير": "jsonpickle.ext.pandas.PandasTimestampHandler",
    "جيسون_بيكل_يكست_بانداس_بانداس_تيميستامب_هاندلير_ريستور": "jsonpickle.ext.pandas.PandasTimestampHandler.restore",
    "جيسون_بيكل_يكست_بانداس_بانداس_تيميستامب_هاندلير_سطّح": "jsonpickle.ext.pandas.PandasTimestampHandler.flatten",
    "جيسون_بيكل_يكست_بانداس_بانداس_دف_هاندلير": "jsonpickle.ext.pandas.PandasDfHandler",
    "جيسون_بيكل_يكست_بانداس_بانداس_دف_هاندلير_ريستور": "jsonpickle.ext.pandas.PandasDfHandler.restore",
    "جيسون_بيكل_يكست_بانداس_بانداس_دف_هاندلير_ريستور_ف_3_3": "jsonpickle.ext.pandas.PandasDfHandler.restore_v3_3",
    "جيسون_بيكل_يكست_بانداس_بانداس_دف_هاندلير_سطّح": "jsonpickle.ext.pandas.PandasDfHandler.flatten",
    "جيسون_بيكل_يكست_بانداس_بانداس_سيريس_هاندلير": "jsonpickle.ext.pandas.PandasSeriesHandler",
    "جيسون_بيكل_يكست_بانداس_بانداس_سيريس_هاندلير_ريستور": "jsonpickle.ext.pandas.PandasSeriesHandler.restore",
    "جيسون_بيكل_يكست_بانداس_بانداس_سيريس_هاندلير_سطّح": "jsonpickle.ext.pandas.PandasSeriesHandler.flatten",
    "جيسون_بيكل_يكست_بانداس_بانداس_فهرس_هاندلير": "jsonpickle.ext.pandas.PandasIndexHandler",
    "جيسون_بيكل_يكست_بانداس_بانداس_فهرس_هاندلير_اسم_بوندلير": "jsonpickle.ext.pandas.PandasIndexHandler.name_bundler",
    "جيسون_بيكل_يكست_بانداس_بانداس_فهرس_هاندلير_ريستور": "jsonpickle.ext.pandas.PandasIndexHandler.restore",
    "جيسون_بيكل_يكست_بانداس_بانداس_فهرس_هاندلير_سطّح": "jsonpickle.ext.pandas.PandasIndexHandler.flatten",
    "جيسون_بيكل_يكست_بانداس_بانداس_مولتي_فهرس_هاندلير": "jsonpickle.ext.pandas.PandasMultiIndexHandler",
    "جيسون_بيكل_يكست_بانداس_بانداس_مولتي_فهرس_هاندلير_اسم_بوندلير": "jsonpickle.ext.pandas.PandasMultiIndexHandler.name_bundler",
    "جيسون_بيكل_يكست_بانداس_بانداس_ينتيرفال_هاندلير": "jsonpickle.ext.pandas.PandasIntervalHandler",
    "جيسون_بيكل_يكست_بانداس_بانداس_ينتيرفال_هاندلير_ريستور": "jsonpickle.ext.pandas.PandasIntervalHandler.restore",
    "جيسون_بيكل_يكست_بانداس_بانداس_ينتيرفال_هاندلير_سطّح": "jsonpickle.ext.pandas.PandasIntervalHandler.flatten",
    "جيسون_بيكل_يكست_بانداس_بد_ديكود": "jsonpickle.ext.pandas.pd_decode",
    "جيسون_بيكل_يكست_بانداس_بد_ينكود": "jsonpickle.ext.pandas.pd_encode",
    "جيسون_بيكل_يكست_بانداس_رل_ديكود": "jsonpickle.ext.pandas.rle_decode",
    "جيسون_بيكل_يكست_بانداس_رل_ينكود": "jsonpickle.ext.pandas.rle_encode",
    "جيسون_بيكل_يكست_بانداس_ريجيستير_هاندليرس": "jsonpickle.ext.pandas.register_handlers",
    "جيسون_بيكل_يكست_بانداس_ماك_اقرأ_كسف_بارامس": "jsonpickle.ext.pandas.make_read_csv_params",
    "جيسون_بيكل_يكست_بانداس_ونريجيستير_هاندليرس": "jsonpickle.ext.pandas.unregister_handlers",
    "جيسون_بيكل_يكست_جمبي_جمبي_MPZ_هاندلير": "jsonpickle.ext.gmpy.GmpyMPZHandler",
    "جيسون_بيكل_يكست_جمبي_جمبي_MPZ_هاندلير_ريستور": "jsonpickle.ext.gmpy.GmpyMPZHandler.restore",
    "جيسون_بيكل_يكست_جمبي_جمبي_MPZ_هاندلير_سطّح": "jsonpickle.ext.gmpy.GmpyMPZHandler.flatten",
    "جيسون_بيكل_يكست_جمبي_ريجيستير_هاندليرس": "jsonpickle.ext.gmpy.register_handlers",
    "جيسون_بيكل_يكست_جمبي_ونريجيستير_هاندليرس": "jsonpickle.ext.gmpy.unregister_handlers",
    "جيسون_بيكل_يكست_نومبي_جلب_بيتيوردير": "jsonpickle.ext.numpy.get_byteorder",
    "جيسون_بيكل_يكست_نومبي_ريجيستير_هاندليرس": "jsonpickle.ext.numpy.register_handlers",
    "جيسون_بيكل_يكست_نومبي_نومبي_D_نوع_هاندلير": "jsonpickle.ext.numpy.NumpyDTypeHandler",
    "جيسون_بيكل_يكست_نومبي_نومبي_D_نوع_هاندلير_ريستور": "jsonpickle.ext.numpy.NumpyDTypeHandler.restore",
    "جيسون_بيكل_يكست_نومبي_نومبي_D_نوع_هاندلير_سطّح": "jsonpickle.ext.numpy.NumpyDTypeHandler.flatten",
    "جيسون_بيكل_يكست_نومبي_نومبي_ND_اري_هاندلير": "jsonpickle.ext.numpy.NumpyNDArrayHandler",
    "جيسون_بيكل_يكست_نومبي_نومبي_ND_اري_هاندلير_بيناري": "jsonpickle.ext.numpy.NumpyNDArrayHandlerBinary",
    "جيسون_بيكل_يكست_نومبي_نومبي_ND_اري_هاندلير_بيناري_ريستور": "jsonpickle.ext.numpy.NumpyNDArrayHandlerBinary.restore",
    "جيسون_بيكل_يكست_نومبي_نومبي_ND_اري_هاندلير_بيناري_ريستور_بيتيوردير": "jsonpickle.ext.numpy.NumpyNDArrayHandlerBinary.restore_byteorder",
    "جيسون_بيكل_يكست_نومبي_نومبي_ND_اري_هاندلير_بيناري_سطّح": "jsonpickle.ext.numpy.NumpyNDArrayHandlerBinary.flatten",
    "جيسون_بيكل_يكست_نومبي_نومبي_ND_اري_هاندلير_بيناري_سطّح_بيتيوردير": "jsonpickle.ext.numpy.NumpyNDArrayHandlerBinary.flatten_byteorder",
    "جيسون_بيكل_يكست_نومبي_نومبي_ND_اري_هاندلير_ريستور": "jsonpickle.ext.numpy.NumpyNDArrayHandler.restore",
    "جيسون_بيكل_يكست_نومبي_نومبي_ND_اري_هاندلير_ريستور_أعلام": "jsonpickle.ext.numpy.NumpyNDArrayHandler.restore_flags",
    "جيسون_بيكل_يكست_نومبي_نومبي_ND_اري_هاندلير_سطّح": "jsonpickle.ext.numpy.NumpyNDArrayHandler.flatten",
    "جيسون_بيكل_يكست_نومبي_نومبي_ND_اري_هاندلير_سطّح_أعلام": "jsonpickle.ext.numpy.NumpyNDArrayHandler.flatten_flags",
    "جيسون_بيكل_يكست_نومبي_نومبي_ND_اري_هاندلير_عرض": "jsonpickle.ext.numpy.NumpyNDArrayHandlerView",
    "جيسون_بيكل_يكست_نومبي_نومبي_ND_اري_هاندلير_عرض_ريستور": "jsonpickle.ext.numpy.NumpyNDArrayHandlerView.restore",
    "جيسون_بيكل_يكست_نومبي_نومبي_ND_اري_هاندلير_عرض_سطّح": "jsonpickle.ext.numpy.NumpyNDArrayHandlerView.flatten",
    "جيسون_بيكل_يكست_نومبي_نومبي_أساس_هاندلير": "jsonpickle.ext.numpy.NumpyBaseHandler",
    "جيسون_بيكل_يكست_نومبي_نومبي_أساس_هاندلير_ريستور_دتيب": "jsonpickle.ext.numpy.NumpyBaseHandler.restore_dtype",
    "جيسون_بيكل_يكست_نومبي_نومبي_أساس_هاندلير_سطّح_دتيب": "jsonpickle.ext.numpy.NumpyBaseHandler.flatten_dtype",
    "جيسون_بيكل_يكست_نومبي_نومبي_تاريخ_ووقت_هاندلير": "jsonpickle.ext.numpy.NumpyDatetimeHandler",
    "جيسون_بيكل_يكست_نومبي_نومبي_تاريخ_ووقت_هاندلير_ريستور": "jsonpickle.ext.numpy.NumpyDatetimeHandler.restore",
    "جيسون_بيكل_يكست_نومبي_نومبي_جينيريك_هاندلير": "jsonpickle.ext.numpy.NumpyGenericHandler",
    "جيسون_بيكل_يكست_نومبي_نومبي_جينيريك_هاندلير_ريستور": "jsonpickle.ext.numpy.NumpyGenericHandler.restore",
    "جيسون_بيكل_يكست_نومبي_نومبي_جينيريك_هاندلير_سطّح": "jsonpickle.ext.numpy.NumpyGenericHandler.flatten",
    "جيسون_بيكل_يكست_نومبي_ونبيكليبل_نومبي_جينيريك_هاندلير": "jsonpickle.ext.numpy.UnpickleableNumpyGenericHandler",
    "جيسون_بيكل_يكست_نومبي_ونبيكليبل_نومبي_جينيريك_هاندلير_ريستور": "jsonpickle.ext.numpy.UnpickleableNumpyGenericHandler.restore",
    "جيسون_بيكل_يكست_نومبي_ونبيكليبل_نومبي_جينيريك_هاندلير_سطّح": "jsonpickle.ext.numpy.UnpickleableNumpyGenericHandler.flatten",
    "جيسون_بيكل_يكست_نومبي_ونريجيستير_هاندليرس": "jsonpickle.ext.numpy.unregister_handlers",
    "جيسون_بيكل_يكست_يامل_ريجيستير": "jsonpickle.ext.yaml.register",
}

JSONPICKLE_CONSTS = {
    "جيسون_بيكل_تاجس_B64": "jsonpickle.tags.B64",
    "جيسون_بيكل_تاجس_B85": "jsonpickle.tags.B85",
    "جيسون_بيكل_تاجس_BYTES": "jsonpickle.tags.BYTES",
    "جيسون_بيكل_تاجس_ID": "jsonpickle.tags.ID",
    "جيسون_بيكل_تاجس_JSON_KEY": "jsonpickle.tags.JSON_KEY",
    "جيسون_بيكل_تاجس_REF": "jsonpickle.tags.REF",
    "جيسون_بيكل_تاجس_REPR": "jsonpickle.tags.REPR",
    "جيسون_بيكل_تاجس_SEQ": "jsonpickle.tags.SEQ",
    "جيسون_بيكل_تاجس_SET": "jsonpickle.tags.SET",
    "جيسون_بيكل_تاجس_STATE": "jsonpickle.tags.STATE",
    "جيسون_بيكل_تاجس_TUPLE": "jsonpickle.tags.TUPLE",
    "جيسون_بيكل_تاجس_TYPE": "jsonpickle.tags.TYPE",
    "جيسون_بيكل_تاجس_بروبيرتي": "jsonpickle.tags.PROPERTY",
    "جيسون_بيكل_تاجس_ريدوك": "jsonpickle.tags.REDUCE",
    "جيسون_بيكل_تاجس_فونكتيون": "jsonpickle.tags.FUNCTION",
    "جيسون_بيكل_تاجس_مكرر": "jsonpickle.tags.ITERATOR",
    "جيسون_بيكل_تاجس_مودول": "jsonpickle.tags.MODULE",
    "جيسون_بيكل_تاجس_نيوارجس": "jsonpickle.tags.NEWARGS",
    "جيسون_بيكل_تاجس_نيوارجسيكس": "jsonpickle.tags.NEWARGSEX",
    "جيسون_بيكل_تاجس_نيوبج": "jsonpickle.tags.NEWOBJ",
    "جيسون_بيكل_تاجس_وبجيكت": "jsonpickle.tags.OBJECT",
    "جيسون_بيكل_تاجس_ينيتارجس": "jsonpickle.tags.INITARGS",
    "جيسون_بيكل_كومبات_PY_MAJOR": "jsonpickle.compat.PY_MAJOR",
}

IMPORT_MODULES = ['jsonpickle', 'jsonpickle.backend', 'jsonpickle.compat', 'jsonpickle.errors', 'jsonpickle.ext.gmpy', 'jsonpickle.ext.numpy', 'jsonpickle.ext.pandas', 'jsonpickle.ext.yaml', 'jsonpickle.handlers', 'jsonpickle.pickler', 'jsonpickle.tags', 'jsonpickle.tags_pd', 'jsonpickle.unpickler', 'jsonpickle.util']
IMPORT_CHECK = r"(?<![\w.])(?:jsonpickle)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSONPICKLE_HELP = [
    "# jsonpickle - تسلسل الكائنات إلى JSON",
]

_JSONPICKLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jsonpickle_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSONPICKLE_CONSTS:
        return JSONPICKLE_CONSTS[word]
    if word in JSONPICKLE_FUNCS:
        return JSONPICKLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSONPICKLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSONPICKLE_TOKEN.sub(_jsonpickle_replace, text)
