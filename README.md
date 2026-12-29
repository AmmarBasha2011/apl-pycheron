Last updated: 2026-12-08

# مكتبة pycheron للغة APL

مكتبة pycheron للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pycheron`.

## التثبيت

```
عمار مكتبة تحميل pycheron
```

أو من داخل مشروعك:

```apl
استورد pycheron
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pycheron`، فلازم تكون متسطبة:

```
pip install pycheron
```

## الكلمات اللي بتضيفها

**116 عنصراً عربياً** (الدوال: 91، الثوابت: 25).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيتشيرون_اوتومل_اوتو_ترينير_اوتو_ترينير` | `pycheron.automl.auto_trainer.AutoTrainer` | دالة |
| `بيتشيرون_اوتومل_اوتو_ترينير_اوتو_ترينير_فيت` | `pycheron.automl.auto_trainer.AutoTrainer.fit` | دالة |
| `بيتشيرون_بريبروسيس_بيبيلين_بريبروسيسور` | `pycheron.preprocess.pipeline.Preprocessor` | دالة |
| `بيتشيرون_بريبروسيس_بيبيلين_بريبروسيسور_ترانسفورم` | `pycheron.preprocess.pipeline.Preprocessor.transform` | دالة |
| `بيتشيرون_بريبروسيس_بيبيلين_بريبروسيسور_ديكود_تارجيت` | `pycheron.preprocess.pipeline.Preprocessor.decode_target` | دالة |
| `بيتشيرون_بريبروسيس_بيبيلين_بريبروسيسور_فيت_ترانسفورم` | `pycheron.preprocess.pipeline.Preprocessor.fit_transform` | دالة |
| `بيتشيرون_بريبروسيس_سكالير_تشوس_سكالير` | `pycheron.preprocess.scaler.choose_scaler` | دالة |
| `بيتشيرون_بريبروسيس_سكالير_هل_تري_باسيد` | `pycheron.preprocess.scaler.is_tree_based` | دالة |
| `بيتشيرون_بريبروسيس_ينكودير_بويلد_كاتيجوريكال_ترانسفورمير` | `pycheron.preprocess.encoder.build_categorical_transformer` | دالة |
| `بيتشيرون_بريبروسيس_ينكودير_ديتيكت_ترتيبي` | `pycheron.preprocess.encoder.detect_ordinal` | دالة |
| `بيتشيرون_بريبروسيس_ينكودير_يكستراكت_تاريخ_ووقت_فيتوريس` | `pycheron.preprocess.encoder.extract_datetime_features` | دالة |
| `بيتشيرون_بلوت_بيانات_بلوتس_ديستريبوتيون` | `pycheron.plot.data_plots.distribution` | دالة |
| `بيتشيرون_بلوت_بيانات_بلوتس_كلاس_بالانك` | `pycheron.plot.data_plots.class_balance` | دالة |
| `بيتشيرون_بلوت_بيانات_بلوتس_كوريلاتيون` | `pycheron.plot.data_plots.correlation` | دالة |
| `بيتشيرون_بلوت_شاب_بلوتس_شاب_سوماري` | `pycheron.plot.shap_plots.shap_summary` | دالة |
| `بيتشيرون_بلوت_شاب_بلوتس_شاب_واتيرفال` | `pycheron.plot.shap_plots.shap_waterfall` | دالة |
| `بيتشيرون_بيانات_بروفيل` | `pycheron.data.profile` | دالة |
| `بيتشيرون_بيانات_بروفيلير_بيانات_بروفيل` | `pycheron.data.profiler.DataProfile` | دالة |
| `بيتشيرون_بيانات_بروفيلير_بيانات_بروفيلير` | `pycheron.data.profiler.DataProfiler` | دالة |
| `بيتشيرون_بيانات_بروفيلير_بيانات_بروفيلير_بروفيل` | `pycheron.data.profiler.DataProfiler.profile` | دالة |
| `بيتشيرون_بيانات_بروفيلير_كويك_بروفيلير` | `pycheron.data.profiler.QuickProfiler` | دالة |
| `بيتشيرون_بيانات_بروفيلير_كويك_بروفيلير_شغّل` | `pycheron.data.profiler.QuickProfiler.run` | دالة |
| `بيتشيرون_بيانات_حمّل` | `pycheron.data.load` | دالة |
| `بيتشيرون_بيانات_سبليتير_سمارت_سبليتير` | `pycheron.data.splitter.SmartSplitter` | دالة |
| `بيتشيرون_بيانات_سبليتير_سمارت_سبليتير_قسّم` | `pycheron.data.splitter.SmartSplitter.split` | دالة |
| `بيتشيرون_بيانات_فاليدات` | `pycheron.data.validate` | دالة |
| `بيتشيرون_بيانات_فاليداتور_بيانات_فاليداتور` | `pycheron.data.validator.DataValidator` | دالة |
| `بيتشيرون_بيانات_فاليداتور_بيانات_فاليداتور_فاليدات` | `pycheron.data.validator.DataValidator.validate` | دالة |
| `بيتشيرون_بيانات_فاليداتور_ستشيما_ديتيكتور` | `pycheron.data.validator.SchemaDetector` | دالة |
| `بيتشيرون_بيانات_فاليداتور_ستشيما_ديتيكتور_ديتيكت` | `pycheron.data.validator.SchemaDetector.detect` | دالة |
| `بيتشيرون_بيانات_فاليداتور_فاليداتيون_ريبورت` | `pycheron.data.validator.ValidationReport` | دالة |
| `بيتشيرون_بيانات_فاليداتور_فاليداتيون_ريبورت_كولومنس_إلى_أسقط` | `pycheron.data.validator.ValidationReport.columns_to_drop` | دالة |
| `بيتشيرون_بيانات_فاليداتور_فاليداتيون_يسوي` | `pycheron.data.validator.ValidationIssue` | دالة |
| `بيتشيرون_بيانات_قسّم` | `pycheron.data.split` | دالة |
| `بيتشيرون_بيانات_كلين` | `pycheron.data.clean` | دالة |
| `بيتشيرون_بيانات_كلينير_اوتو_كلينير` | `pycheron.data.cleaner.AutoCleaner` | دالة |
| `بيتشيرون_بيانات_كلينير_اوتو_كلينير_ترانسفورم` | `pycheron.data.cleaner.AutoCleaner.transform` | دالة |
| `بيتشيرون_بيانات_كلينير_اوتو_كلينير_فيت_ترانسفورم` | `pycheron.data.cleaner.AutoCleaner.fit_transform` | دالة |
| `بيتشيرون_بيانات_لودير_بيانات_لودير` | `pycheron.data.loader.DataLoader` | دالة |
| `بيتشيرون_بيانات_لودير_بيانات_لودير_حمّل` | `pycheron.data.loader.DataLoader.load` | دالة |
| `بيتشيرون_بيانات_لودير_بيانات_لودير_هاش` | `pycheron.data.loader.DataLoader.hash` | دالة |
| `بيتشيرون_بيرسيستينك_موديل_ستور_موديل_ستور` | `pycheron.persistence.model_store.ModelStore` | دالة |
| `بيتشيرون_بيرسيستينك_موديل_ستور_موديل_ستور_حمّل` | `pycheron.persistence.model_store.ModelStore.load` | دالة |
| `بيتشيرون_بيرسيستينك_موديل_ستور_موديل_ستور_ساف` | `pycheron.persistence.model_store.ModelStore.save` | دالة |
| `بيتشيرون_بيرسيستينك_موديل_ستور_موديل_ستور_قائمة_فيرسيونس` | `pycheron.persistence.model_store.ModelStore.list_versions` | دالة |
| `بيتشيرون_تراكينج_امسح` | `pycheron.tracking.clear` | دالة |
| `بيتشيرون_تراكينج_جلب_شغّل` | `pycheron.tracking.get_run` | دالة |
| `بيتشيرون_تراكينج_سجل` | `pycheron.tracking.log` | دالة |
| `بيتشيرون_تراكينج_ليديربورد` | `pycheron.tracking.leaderboard` | دالة |
| `بيتشيرون_ترين_ترينيد_موديل_ترينيد_موديل` | `pycheron.train.trained_model.TrainedModel` | دالة |
| `بيتشيرون_ترين_ترينيد_موديل_ترينيد_موديل_بريديكت` | `pycheron.train.trained_model.TrainedModel.predict` | دالة |
| `بيتشيرون_ترين_ترينيد_موديل_ترينيد_موديل_بريديكت_بروبا` | `pycheron.train.trained_model.TrainedModel.predict_proba` | دالة |
| `بيتشيرون_ترين_ترينيد_موديل_ترينيد_موديل_ساف` | `pycheron.train.trained_model.TrainedModel.save` | دالة |
| `بيتشيرون_ترين_ترينيد_موديل_ترينيد_موديل_ليديربورد` | `pycheron.train.trained_model.TrainedModel.leaderboard` | دالة |
| `بيتشيرون_ترين_ترينيد_موديل_ترينيد_موديل_يفالوات` | `pycheron.train.trained_model.TrainedModel.evaluate` | دالة |
| `بيتشيرون_ترين_ترينيد_موديل_ترينيد_موديل_يكسبلين` | `pycheron.train.trained_model.TrainedModel.explain` | دالة |
| `بيتشيرون_ترين_ترينير_تاسك_ديتيكتور` | `pycheron.train.trainer.TaskDetector` | دالة |
| `بيتشيرون_ترين_ترينير_تاسك_ديتيكتور_ديتيكت` | `pycheron.train.trainer.TaskDetector.detect` | دالة |
| `بيتشيرون_ترين_ترينير_ترينير` | `pycheron.train.trainer.Trainer` | دالة |
| `بيتشيرون_ترين_ترينير_ترينير_فيت` | `pycheron.train.trainer.Trainer.fit` | دالة |
| `بيتشيرون_ريجيستري_موديل_ريجيستري_الجوريثم_ميتا` | `pycheron.registry.model_registry.AlgorithmMeta` | دالة |
| `بيتشيرون_ريجيستري_موديل_ريجيستري_الجوريثم_ميتا_بويلد` | `pycheron.registry.model_registry.AlgorithmMeta.build` | دالة |
| `بيتشيرون_ريجيستري_موديل_ريجيستري_الجوريثم_ميتا_سوبورتس` | `pycheron.registry.model_registry.AlgorithmMeta.supports` | دالة |
| `بيتشيرون_ريجيستري_موديل_ريجيستري_ريجيستير_الجوريثم` | `pycheron.registry.model_registry.register_algorithm` | دالة |
| `بيتشيرون_ريجيستري_موديل_ريجيستري_موديل_ريجيستري` | `pycheron.registry.model_registry.ModelRegistry` | دالة |
| `بيتشيرون_ريجيستري_موديل_ريجيستري_موديل_ريجيستري_جلب` | `pycheron.registry.model_registry.ModelRegistry.get` | دالة |
| `بيتشيرون_ريجيستري_موديل_ريجيستري_موديل_ريجيستري_ريجيستير` | `pycheron.registry.model_registry.ModelRegistry.register` | دالة |
| `بيتشيرون_ريجيستري_موديل_ريجيستري_موديل_ريجيستري_ريكوميند` | `pycheron.registry.model_registry.ModelRegistry.recommend` | دالة |
| `بيتشيرون_ريجيستري_موديل_ريجيستري_موديل_ريجيستري_قائمة_ناميس` | `pycheron.registry.model_registry.ModelRegistry.list_names` | دالة |
| `بيتشيرون_ريجيستري_موديل_ريجيستري_موديل_ريجيستري_ينستانك` | `pycheron.registry.model_registry.ModelRegistry.instance` | دالة |
| `بيتشيرون_وبتيميز_تونير_وبتيميزير` | `pycheron.optimize.tuner.Optimizer` | دالة |
| `بيتشيرون_وبتيميز_تونير_وبتيميزير_وبتيميز` | `pycheron.optimize.tuner.Optimizer.optimize` | دالة |
| `بيتشيرون_وتيلس_أنواع_تاسك_نوع` | `pycheron.utils.types.TaskType` | دالة |
| `بيتشيرون_وتيلس_أنواع_كولومن_نوع` | `pycheron.utils.types.ColumnType` | دالة |
| `بيتشيرون_وتيلس_تسجيل_جلب_لوجير` | `pycheron.utils.logging.get_logger` | دالة |
| `بيتشيرون_وتيلس_تسجيل_ستاج_لوجير` | `pycheron.utils.logging.StageLogger` | دالة |
| `بيتشيرون_يفالوات_كومبار` | `pycheron.evaluate.compare` | دالة |
| `بيتشيرون_يفالوات_يفالواتور_يفالواتور` | `pycheron.evaluate.evaluator.Evaluator` | دالة |
| `بيتشيرون_يفالوات_يفالواتور_يفالواتور_كف_سكورينج_متري` | `pycheron.evaluate.evaluator.Evaluator.cv_scoring_metric` | دالة |
| `بيتشيرون_يفالوات_يفالواتور_يفالواتور_يفالوات` | `pycheron.evaluate.evaluator.Evaluator.evaluate` | دالة |
| `بيتشيرون_يفالوات_يفالواتور_يفالواتيون_ريبورت` | `pycheron.evaluate.evaluator.EvaluationReport` | دالة |
| `بيتشيرون_يفالوات_يفالواتور_يفالواتيون_ريبورت_إلى_قاموس` | `pycheron.evaluate.evaluator.EvaluationReport.to_dict` | دالة |
| `بيتشيرون_يفالوات_يفالواتور_يفالواتيون_ريبورت_ديسبلي` | `pycheron.evaluate.evaluator.EvaluationReport.display` | دالة |
| `بيتشيرون_يكسبلين_يكسبلينير_يكسبلاناتيون` | `pycheron.explain.explainer.Explanation` | دالة |
| `بيتشيرون_يكسبلين_يكسبلينير_يكسبلاناتيون_بلوت` | `pycheron.explain.explainer.Explanation.plot` | دالة |
| `بيتشيرون_يكسبلين_يكسبلينير_يكسبلاناتيون_سوماري` | `pycheron.explain.explainer.Explanation.summary` | دالة |
| `بيتشيرون_يكسبلين_يكسبلينير_يكسبلاناتيون_واتيرفال` | `pycheron.explain.explainer.Explanation.waterfall` | دالة |
| `بيتشيرون_يكسبلين_يكسبلينير_يكسبلينير` | `pycheron.explain.explainer.Explainer` | دالة |
| `بيتشيرون_يكسبلين_يكسبلينير_يكسبلينير_يكسبلين` | `pycheron.explain.explainer.Explainer.explain` | دالة |
| `بيتشيرون_ينفير_بريديكت_فروم_ملف` | `pycheron.infer.predict_from_file` | دالة |
| `بيتشيرون_ينفير_سيرف` | `pycheron.infer.serve` | دالة |
| `بيتشيرون_بريبروسيس_سكالير_HIGH_SKEW_ثريشولد` | `pycheron.preprocess.scaler.HIGH_SKEW_THRESHOLD` | ثابت |
| `بيتشيرون_بريبروسيس_سكالير_روبوست_بريفيرينك_فراكتيون` | `pycheron.preprocess.scaler.ROBUST_PREFERENCE_FRACTION` | ثابت |
| `بيتشيرون_بلوت_شاب_بلوتس_TYPE_تشيكينج` | `pycheron.plot.shap_plots.TYPE_CHECKING` | ثابت |
| `بيتشيرون_بيانات_فاليداتور_بيانات_فاليداتور_ميسينج_DROP_ثريشولد` | `pycheron.data.validator.DataValidator.MISSING_DROP_THRESHOLD` | ثابت |
| `بيتشيرون_بيانات_فاليداتور_بيانات_فاليداتور_ميسينج_WARN_ثريشولد` | `pycheron.data.validator.DataValidator.MISSING_WARN_THRESHOLD` | ثابت |
| `بيتشيرون_بيانات_فاليداتور_ستشيما_ديتيكتور_HIGH_كارديناليتي_ثريشولد` | `pycheron.data.validator.SchemaDetector.HIGH_CARDINALITY_THRESHOLD` | ثابت |
| `بيتشيرون_بيانات_فاليداتور_ستشيما_ديتيكتور_MAX_كاتيجوريس` | `pycheron.data.validator.SchemaDetector.MAX_CATEGORIES` | ثابت |
| `بيتشيرون_بيرسيستينك_موديل_ستور_MODEL_FILE` | `pycheron.persistence.model_store.MODEL_FILE` | ثابت |
| `بيتشيرون_بيرسيستينك_موديل_ستور_TYPE_تشيكينج` | `pycheron.persistence.model_store.TYPE_CHECKING` | ثابت |
| `بيتشيرون_بيرسيستينك_موديل_ستور_مانيفيست_FILE` | `pycheron.persistence.model_store.MANIFEST_FILE` | ثابت |
| `بيتشيرون_تراكينج_TYPE_تشيكينج` | `pycheron.tracking.TYPE_CHECKING` | ثابت |
| `بيتشيرون_ترين_ترينير_تاسك_ديتيكتور_كلاسيفيكاتيون_ثريشولد` | `pycheron.train.trainer.TaskDetector.CLASSIFICATION_THRESHOLD` | ثابت |
| `بيتشيرون_وتيلس_أنواع_تاسك_نوع_بيناري_كلاسيفيكاتيون` | `pycheron.utils.types.TaskType.BINARY_CLASSIFICATION` | ثابت |
| `بيتشيرون_وتيلس_أنواع_تاسك_نوع_ريجريسيون` | `pycheron.utils.types.TaskType.REGRESSION` | ثابت |
| `بيتشيرون_وتيلس_أنواع_تاسك_نوع_مولتيكلاس_كلاسيفيكاتيون` | `pycheron.utils.types.TaskType.MULTICLASS_CLASSIFICATION` | ثابت |
| `بيتشيرون_وتيلس_أنواع_تاسك_نوع_ونكنون` | `pycheron.utils.types.TaskType.UNKNOWN` | ثابت |
| `بيتشيرون_وتيلس_أنواع_كولومن_نوع_ID` | `pycheron.utils.types.ColumnType.ID` | ثابت |
| `بيتشيرون_وتيلس_أنواع_كولومن_نوع_TEXT` | `pycheron.utils.types.ColumnType.TEXT` | ثابت |
| `بيتشيرون_وتيلس_أنواع_كولومن_نوع_بولين` | `pycheron.utils.types.ColumnType.BOOLEAN` | ثابت |
| `بيتشيرون_وتيلس_أنواع_كولومن_نوع_تارجيت` | `pycheron.utils.types.ColumnType.TARGET` | ثابت |
| `بيتشيرون_وتيلس_أنواع_كولومن_نوع_تاريخ_ووقت` | `pycheron.utils.types.ColumnType.DATETIME` | ثابت |
| `بيتشيرون_وتيلس_أنواع_كولومن_نوع_كاتيجوريكال` | `pycheron.utils.types.ColumnType.CATEGORICAL` | ثابت |
| `بيتشيرون_وتيلس_أنواع_كولومن_نوع_كونستانت` | `pycheron.utils.types.ColumnType.CONSTANT` | ثابت |
| `بيتشيرون_وتيلس_أنواع_كولومن_نوع_نوميريك` | `pycheron.utils.types.ColumnType.NUMERIC` | ثابت |
| `بيتشيرون_ينفير_TYPE_تشيكينج` | `pycheron.infer.TYPE_CHECKING` | ثابت |
