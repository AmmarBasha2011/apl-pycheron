"""مولّد تلقائياً — مكتبة pycheron لـ APL.

مكتبة pycheron للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pycheron، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYCHERON_FUNCS = {
    "بيتشيرون_اوتومل_اوتو_ترينير_اوتو_ترينير": "pycheron.automl.auto_trainer.AutoTrainer",
    "بيتشيرون_اوتومل_اوتو_ترينير_اوتو_ترينير_فيت": "pycheron.automl.auto_trainer.AutoTrainer.fit",
    "بيتشيرون_بريبروسيس_بيبيلين_بريبروسيسور": "pycheron.preprocess.pipeline.Preprocessor",
    "بيتشيرون_بريبروسيس_بيبيلين_بريبروسيسور_ترانسفورم": "pycheron.preprocess.pipeline.Preprocessor.transform",
    "بيتشيرون_بريبروسيس_بيبيلين_بريبروسيسور_ديكود_تارجيت": "pycheron.preprocess.pipeline.Preprocessor.decode_target",
    "بيتشيرون_بريبروسيس_بيبيلين_بريبروسيسور_فيت_ترانسفورم": "pycheron.preprocess.pipeline.Preprocessor.fit_transform",
    "بيتشيرون_بريبروسيس_سكالير_تشوس_سكالير": "pycheron.preprocess.scaler.choose_scaler",
    "بيتشيرون_بريبروسيس_سكالير_هل_تري_باسيد": "pycheron.preprocess.scaler.is_tree_based",
    "بيتشيرون_بريبروسيس_ينكودير_بويلد_كاتيجوريكال_ترانسفورمير": "pycheron.preprocess.encoder.build_categorical_transformer",
    "بيتشيرون_بريبروسيس_ينكودير_ديتيكت_ترتيبي": "pycheron.preprocess.encoder.detect_ordinal",
    "بيتشيرون_بريبروسيس_ينكودير_يكستراكت_تاريخ_ووقت_فيتوريس": "pycheron.preprocess.encoder.extract_datetime_features",
    "بيتشيرون_بلوت_بيانات_بلوتس_ديستريبوتيون": "pycheron.plot.data_plots.distribution",
    "بيتشيرون_بلوت_بيانات_بلوتس_كلاس_بالانك": "pycheron.plot.data_plots.class_balance",
    "بيتشيرون_بلوت_بيانات_بلوتس_كوريلاتيون": "pycheron.plot.data_plots.correlation",
    "بيتشيرون_بلوت_شاب_بلوتس_شاب_سوماري": "pycheron.plot.shap_plots.shap_summary",
    "بيتشيرون_بلوت_شاب_بلوتس_شاب_واتيرفال": "pycheron.plot.shap_plots.shap_waterfall",
    "بيتشيرون_بيانات_بروفيل": "pycheron.data.profile",
    "بيتشيرون_بيانات_بروفيلير_بيانات_بروفيل": "pycheron.data.profiler.DataProfile",
    "بيتشيرون_بيانات_بروفيلير_بيانات_بروفيلير": "pycheron.data.profiler.DataProfiler",
    "بيتشيرون_بيانات_بروفيلير_بيانات_بروفيلير_بروفيل": "pycheron.data.profiler.DataProfiler.profile",
    "بيتشيرون_بيانات_بروفيلير_كويك_بروفيلير": "pycheron.data.profiler.QuickProfiler",
    "بيتشيرون_بيانات_بروفيلير_كويك_بروفيلير_شغّل": "pycheron.data.profiler.QuickProfiler.run",
    "بيتشيرون_بيانات_حمّل": "pycheron.data.load",
    "بيتشيرون_بيانات_سبليتير_سمارت_سبليتير": "pycheron.data.splitter.SmartSplitter",
    "بيتشيرون_بيانات_سبليتير_سمارت_سبليتير_قسّم": "pycheron.data.splitter.SmartSplitter.split",
    "بيتشيرون_بيانات_فاليدات": "pycheron.data.validate",
    "بيتشيرون_بيانات_فاليداتور_بيانات_فاليداتور": "pycheron.data.validator.DataValidator",
    "بيتشيرون_بيانات_فاليداتور_بيانات_فاليداتور_فاليدات": "pycheron.data.validator.DataValidator.validate",
    "بيتشيرون_بيانات_فاليداتور_ستشيما_ديتيكتور": "pycheron.data.validator.SchemaDetector",
    "بيتشيرون_بيانات_فاليداتور_ستشيما_ديتيكتور_ديتيكت": "pycheron.data.validator.SchemaDetector.detect",
    "بيتشيرون_بيانات_فاليداتور_فاليداتيون_ريبورت": "pycheron.data.validator.ValidationReport",
    "بيتشيرون_بيانات_فاليداتور_فاليداتيون_ريبورت_كولومنس_إلى_أسقط": "pycheron.data.validator.ValidationReport.columns_to_drop",
    "بيتشيرون_بيانات_فاليداتور_فاليداتيون_يسوي": "pycheron.data.validator.ValidationIssue",
    "بيتشيرون_بيانات_قسّم": "pycheron.data.split",
    "بيتشيرون_بيانات_كلين": "pycheron.data.clean",
    "بيتشيرون_بيانات_كلينير_اوتو_كلينير": "pycheron.data.cleaner.AutoCleaner",
    "بيتشيرون_بيانات_كلينير_اوتو_كلينير_ترانسفورم": "pycheron.data.cleaner.AutoCleaner.transform",
    "بيتشيرون_بيانات_كلينير_اوتو_كلينير_فيت_ترانسفورم": "pycheron.data.cleaner.AutoCleaner.fit_transform",
    "بيتشيرون_بيانات_لودير_بيانات_لودير": "pycheron.data.loader.DataLoader",
    "بيتشيرون_بيانات_لودير_بيانات_لودير_حمّل": "pycheron.data.loader.DataLoader.load",
    "بيتشيرون_بيانات_لودير_بيانات_لودير_هاش": "pycheron.data.loader.DataLoader.hash",
    "بيتشيرون_بيرسيستينك_موديل_ستور_موديل_ستور": "pycheron.persistence.model_store.ModelStore",
    "بيتشيرون_بيرسيستينك_موديل_ستور_موديل_ستور_حمّل": "pycheron.persistence.model_store.ModelStore.load",
    "بيتشيرون_بيرسيستينك_موديل_ستور_موديل_ستور_ساف": "pycheron.persistence.model_store.ModelStore.save",
    "بيتشيرون_بيرسيستينك_موديل_ستور_موديل_ستور_قائمة_فيرسيونس": "pycheron.persistence.model_store.ModelStore.list_versions",
    "بيتشيرون_تراكينج_امسح": "pycheron.tracking.clear",
    "بيتشيرون_تراكينج_جلب_شغّل": "pycheron.tracking.get_run",
    "بيتشيرون_تراكينج_سجل": "pycheron.tracking.log",
    "بيتشيرون_تراكينج_ليديربورد": "pycheron.tracking.leaderboard",
    "بيتشيرون_ترين_ترينيد_موديل_ترينيد_موديل": "pycheron.train.trained_model.TrainedModel",
    "بيتشيرون_ترين_ترينيد_موديل_ترينيد_موديل_بريديكت": "pycheron.train.trained_model.TrainedModel.predict",
    "بيتشيرون_ترين_ترينيد_موديل_ترينيد_موديل_بريديكت_بروبا": "pycheron.train.trained_model.TrainedModel.predict_proba",
    "بيتشيرون_ترين_ترينيد_موديل_ترينيد_موديل_ساف": "pycheron.train.trained_model.TrainedModel.save",
    "بيتشيرون_ترين_ترينيد_موديل_ترينيد_موديل_ليديربورد": "pycheron.train.trained_model.TrainedModel.leaderboard",
    "بيتشيرون_ترين_ترينيد_موديل_ترينيد_موديل_يفالوات": "pycheron.train.trained_model.TrainedModel.evaluate",
    "بيتشيرون_ترين_ترينيد_موديل_ترينيد_موديل_يكسبلين": "pycheron.train.trained_model.TrainedModel.explain",
    "بيتشيرون_ترين_ترينير_تاسك_ديتيكتور": "pycheron.train.trainer.TaskDetector",
    "بيتشيرون_ترين_ترينير_تاسك_ديتيكتور_ديتيكت": "pycheron.train.trainer.TaskDetector.detect",
    "بيتشيرون_ترين_ترينير_ترينير": "pycheron.train.trainer.Trainer",
    "بيتشيرون_ترين_ترينير_ترينير_فيت": "pycheron.train.trainer.Trainer.fit",
    "بيتشيرون_ريجيستري_موديل_ريجيستري_الجوريثم_ميتا": "pycheron.registry.model_registry.AlgorithmMeta",
    "بيتشيرون_ريجيستري_موديل_ريجيستري_الجوريثم_ميتا_بويلد": "pycheron.registry.model_registry.AlgorithmMeta.build",
    "بيتشيرون_ريجيستري_موديل_ريجيستري_الجوريثم_ميتا_سوبورتس": "pycheron.registry.model_registry.AlgorithmMeta.supports",
    "بيتشيرون_ريجيستري_موديل_ريجيستري_ريجيستير_الجوريثم": "pycheron.registry.model_registry.register_algorithm",
    "بيتشيرون_ريجيستري_موديل_ريجيستري_موديل_ريجيستري": "pycheron.registry.model_registry.ModelRegistry",
    "بيتشيرون_ريجيستري_موديل_ريجيستري_موديل_ريجيستري_جلب": "pycheron.registry.model_registry.ModelRegistry.get",
    "بيتشيرون_ريجيستري_موديل_ريجيستري_موديل_ريجيستري_ريجيستير": "pycheron.registry.model_registry.ModelRegistry.register",
    "بيتشيرون_ريجيستري_موديل_ريجيستري_موديل_ريجيستري_ريكوميند": "pycheron.registry.model_registry.ModelRegistry.recommend",
    "بيتشيرون_ريجيستري_موديل_ريجيستري_موديل_ريجيستري_قائمة_ناميس": "pycheron.registry.model_registry.ModelRegistry.list_names",
    "بيتشيرون_ريجيستري_موديل_ريجيستري_موديل_ريجيستري_ينستانك": "pycheron.registry.model_registry.ModelRegistry.instance",
    "بيتشيرون_وبتيميز_تونير_وبتيميزير": "pycheron.optimize.tuner.Optimizer",
    "بيتشيرون_وبتيميز_تونير_وبتيميزير_وبتيميز": "pycheron.optimize.tuner.Optimizer.optimize",
    "بيتشيرون_وتيلس_أنواع_تاسك_نوع": "pycheron.utils.types.TaskType",
    "بيتشيرون_وتيلس_أنواع_كولومن_نوع": "pycheron.utils.types.ColumnType",
    "بيتشيرون_وتيلس_تسجيل_جلب_لوجير": "pycheron.utils.logging.get_logger",
    "بيتشيرون_وتيلس_تسجيل_ستاج_لوجير": "pycheron.utils.logging.StageLogger",
    "بيتشيرون_يفالوات_كومبار": "pycheron.evaluate.compare",
    "بيتشيرون_يفالوات_يفالواتور_يفالواتور": "pycheron.evaluate.evaluator.Evaluator",
    "بيتشيرون_يفالوات_يفالواتور_يفالواتور_كف_سكورينج_متري": "pycheron.evaluate.evaluator.Evaluator.cv_scoring_metric",
    "بيتشيرون_يفالوات_يفالواتور_يفالواتور_يفالوات": "pycheron.evaluate.evaluator.Evaluator.evaluate",
    "بيتشيرون_يفالوات_يفالواتور_يفالواتيون_ريبورت": "pycheron.evaluate.evaluator.EvaluationReport",
    "بيتشيرون_يفالوات_يفالواتور_يفالواتيون_ريبورت_إلى_قاموس": "pycheron.evaluate.evaluator.EvaluationReport.to_dict",
    "بيتشيرون_يفالوات_يفالواتور_يفالواتيون_ريبورت_ديسبلي": "pycheron.evaluate.evaluator.EvaluationReport.display",
    "بيتشيرون_يكسبلين_يكسبلينير_يكسبلاناتيون": "pycheron.explain.explainer.Explanation",
    "بيتشيرون_يكسبلين_يكسبلينير_يكسبلاناتيون_بلوت": "pycheron.explain.explainer.Explanation.plot",
    "بيتشيرون_يكسبلين_يكسبلينير_يكسبلاناتيون_سوماري": "pycheron.explain.explainer.Explanation.summary",
    "بيتشيرون_يكسبلين_يكسبلينير_يكسبلاناتيون_واتيرفال": "pycheron.explain.explainer.Explanation.waterfall",
    "بيتشيرون_يكسبلين_يكسبلينير_يكسبلينير": "pycheron.explain.explainer.Explainer",
    "بيتشيرون_يكسبلين_يكسبلينير_يكسبلينير_يكسبلين": "pycheron.explain.explainer.Explainer.explain",
    "بيتشيرون_ينفير_بريديكت_فروم_ملف": "pycheron.infer.predict_from_file",
    "بيتشيرون_ينفير_سيرف": "pycheron.infer.serve",
}

PYCHERON_CONSTS = {
    "بيتشيرون_بريبروسيس_سكالير_HIGH_SKEW_ثريشولد": "pycheron.preprocess.scaler.HIGH_SKEW_THRESHOLD",
    "بيتشيرون_بريبروسيس_سكالير_روبوست_بريفيرينك_فراكتيون": "pycheron.preprocess.scaler.ROBUST_PREFERENCE_FRACTION",
    "بيتشيرون_بلوت_شاب_بلوتس_TYPE_تشيكينج": "pycheron.plot.shap_plots.TYPE_CHECKING",
    "بيتشيرون_بيانات_فاليداتور_بيانات_فاليداتور_ميسينج_DROP_ثريشولد": "pycheron.data.validator.DataValidator.MISSING_DROP_THRESHOLD",
    "بيتشيرون_بيانات_فاليداتور_بيانات_فاليداتور_ميسينج_WARN_ثريشولد": "pycheron.data.validator.DataValidator.MISSING_WARN_THRESHOLD",
    "بيتشيرون_بيانات_فاليداتور_ستشيما_ديتيكتور_HIGH_كارديناليتي_ثريشولد": "pycheron.data.validator.SchemaDetector.HIGH_CARDINALITY_THRESHOLD",
    "بيتشيرون_بيانات_فاليداتور_ستشيما_ديتيكتور_MAX_كاتيجوريس": "pycheron.data.validator.SchemaDetector.MAX_CATEGORIES",
    "بيتشيرون_بيرسيستينك_موديل_ستور_MODEL_FILE": "pycheron.persistence.model_store.MODEL_FILE",
    "بيتشيرون_بيرسيستينك_موديل_ستور_TYPE_تشيكينج": "pycheron.persistence.model_store.TYPE_CHECKING",
    "بيتشيرون_بيرسيستينك_موديل_ستور_مانيفيست_FILE": "pycheron.persistence.model_store.MANIFEST_FILE",
    "بيتشيرون_تراكينج_TYPE_تشيكينج": "pycheron.tracking.TYPE_CHECKING",
    "بيتشيرون_ترين_ترينير_تاسك_ديتيكتور_كلاسيفيكاتيون_ثريشولد": "pycheron.train.trainer.TaskDetector.CLASSIFICATION_THRESHOLD",
    "بيتشيرون_وتيلس_أنواع_تاسك_نوع_بيناري_كلاسيفيكاتيون": "pycheron.utils.types.TaskType.BINARY_CLASSIFICATION",
    "بيتشيرون_وتيلس_أنواع_تاسك_نوع_ريجريسيون": "pycheron.utils.types.TaskType.REGRESSION",
    "بيتشيرون_وتيلس_أنواع_تاسك_نوع_مولتيكلاس_كلاسيفيكاتيون": "pycheron.utils.types.TaskType.MULTICLASS_CLASSIFICATION",
    "بيتشيرون_وتيلس_أنواع_تاسك_نوع_ونكنون": "pycheron.utils.types.TaskType.UNKNOWN",
    "بيتشيرون_وتيلس_أنواع_كولومن_نوع_ID": "pycheron.utils.types.ColumnType.ID",
    "بيتشيرون_وتيلس_أنواع_كولومن_نوع_TEXT": "pycheron.utils.types.ColumnType.TEXT",
    "بيتشيرون_وتيلس_أنواع_كولومن_نوع_بولين": "pycheron.utils.types.ColumnType.BOOLEAN",
    "بيتشيرون_وتيلس_أنواع_كولومن_نوع_تارجيت": "pycheron.utils.types.ColumnType.TARGET",
    "بيتشيرون_وتيلس_أنواع_كولومن_نوع_تاريخ_ووقت": "pycheron.utils.types.ColumnType.DATETIME",
    "بيتشيرون_وتيلس_أنواع_كولومن_نوع_كاتيجوريكال": "pycheron.utils.types.ColumnType.CATEGORICAL",
    "بيتشيرون_وتيلس_أنواع_كولومن_نوع_كونستانت": "pycheron.utils.types.ColumnType.CONSTANT",
    "بيتشيرون_وتيلس_أنواع_كولومن_نوع_نوميريك": "pycheron.utils.types.ColumnType.NUMERIC",
    "بيتشيرون_ينفير_TYPE_تشيكينج": "pycheron.infer.TYPE_CHECKING",
}

IMPORT_MODULES = ['pycheron', 'pycheron.automl.auto_trainer', 'pycheron.config.settings', 'pycheron.data', 'pycheron.data.cleaner', 'pycheron.data.loader', 'pycheron.data.profiler', 'pycheron.data.splitter', 'pycheron.data.validator', 'pycheron.evaluate', 'pycheron.evaluate.evaluator', 'pycheron.explain.explainer', 'pycheron.infer', 'pycheron.optimize.tuner', 'pycheron.persistence.model_store', 'pycheron.plot.confusion_matrix', 'pycheron.plot.data_plots', 'pycheron.plot.feature_importance', 'pycheron.plot.learning_curve', 'pycheron.plot.shap_plots', 'pycheron.preprocess.encoder', 'pycheron.preprocess.pipeline', 'pycheron.preprocess.scaler', 'pycheron.registry.model_registry', 'pycheron.tracking', 'pycheron.train.trained_model', 'pycheron.train.trainer', 'pycheron.utils.logging', 'pycheron.utils.types']
IMPORT_CHECK = r"(?<![\w.])(?:pycheron)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYCHERON_HELP = [
    "# pycheron - مكتبة pycheron للغة APL",
]

_PYCHERON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pycheron_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYCHERON_CONSTS:
        return PYCHERON_CONSTS[word]
    if word in PYCHERON_FUNCS:
        return PYCHERON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYCHERON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYCHERON_TOKEN.sub(_pycheron_replace, text)
