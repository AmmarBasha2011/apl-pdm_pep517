Last updated: 2026-12-07

# مكتبة pdm_pep517 للغة APL

مكتبة pdm للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pdm`.

## التثبيت

```
عمار مكتبة تحميل pdm_pep517
```

أو من داخل مشروعك:

```apl
استورد pdm
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pdm`، فلازم تكون متسطبة:

```
pip install pdm-pep517
```

## الكلمات اللي بتضيفها

**120 عنصراً عربياً** (الدوال: 102، الثوابت: 18).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بدم_بيب_517_أساس_بويلدير` | `pdm.pep517.base.Builder` | دالة |
| `بدم_بيب_517_أساس_بويلدير_بويلد` | `pdm.pep517.base.Builder.build` | دالة |
| `بدم_بيب_517_أساس_بويلدير_جد_فيليس_إلى_أضف` | `pdm.pep517.base.Builder.find_files_to_add` | دالة |
| `بدم_بيب_517_أساس_بويلدير_جد_ليسينس_فيليس` | `pdm.pep517.base.Builder.find_license_files` | دالة |
| `بدم_بيب_517_أساس_بويلدير_فورمات_بكجينفو` | `pdm.pep517.base.Builder.format_pkginfo` | دالة |
| `بدم_بيب_517_أساس_بويلدير_فورمات_سيتوب_بي` | `pdm.pep517.base.Builder.format_setup_py` | دالة |
| `بدم_بيب_517_أساس_بويلدير_ينسور_سيتوب_بي` | `pdm.pep517.base.Builder.ensure_setup_py` | دالة |
| `بدم_بيب_517_أساس_هل_سام_ور_ديسيندانت_مسار` | `pdm.pep517.base.is_same_or_descendant_path` | دالة |
| `بدم_بيب_517_ابي_بريبار_ميتاداتا_فور_بويلد_وهيل` | `pdm.pep517.api.prepare_metadata_for_build_wheel` | دالة |
| `بدم_بيب_517_ابي_بريبار_ميتاداتا_فور_بويلد_يديتابل` | `pdm.pep517.api.prepare_metadata_for_build_editable` | دالة |
| `بدم_بيب_517_ابي_بويلد_سديست` | `pdm.pep517.api.build_sdist` | دالة |
| `بدم_بيب_517_ابي_بويلد_وهيل` | `pdm.pep517.api.build_wheel` | دالة |
| `بدم_بيب_517_ابي_بويلد_يديتابل` | `pdm.pep517.api.build_editable` | دالة |
| `بدم_بيب_517_ابي_جلب_ريكويريس_فور_بويلد_سديست` | `pdm.pep517.api.get_requires_for_build_sdist` | دالة |
| `بدم_بيب_517_ابي_جلب_ريكويريس_فور_بويلد_وهيل` | `pdm.pep517.api.get_requires_for_build_wheel` | دالة |
| `بدم_بيب_517_سديست_سديست_بويلدير` | `pdm.pep517.sdist.SdistBuilder` | دالة |
| `بدم_بيب_517_سديست_سديست_بويلدير_بويلد` | `pdm.pep517.sdist.SdistBuilder.build` | دالة |
| `بدم_بيب_517_سديست_كلين_تارينفو` | `pdm.pep517.sdist.clean_tarinfo` | دالة |
| `بدم_بيب_517_سديست_نورماليز_ملف_بيرميسيونس` | `pdm.pep517.sdist.normalize_file_permissions` | دالة |
| `بدم_بيب_517_سكم_تاج_إلى_فيرسيون` | `pdm.pep517.scm.tag_to_version` | دالة |
| `بدم_بيب_517_سكم_تاجس_إلى_فيرسيونس` | `pdm.pep517.scm.tags_to_versions` | دالة |
| `بدم_بيب_517_سكم_جلب_فيرسيون_فروم_سكم` | `pdm.pep517.scm.get_version_from_scm` | دالة |
| `بدم_بيب_517_سكم_جلب_لاتيست_نورماليزابل_تاج` | `pdm.pep517.scm.get_latest_normalizable_tag` | دالة |
| `بدم_بيب_517_سكم_جويس_التالي_فيرسيون` | `pdm.pep517.scm.guess_next_version` | دالة |
| `بدم_بيب_517_سكم_جيت_بارس_فيرسيون` | `pdm.pep517.scm.git_parse_version` | دالة |
| `بدم_بيب_517_سكم_فورمات_فيرسيون` | `pdm.pep517.scm.format_version` | دالة |
| `بدم_بيب_517_سكم_فيرسيون_معلومات` | `pdm.pep517.scm.VersionInfo` | دالة |
| `بدم_بيب_517_سكم_ميتا` | `pdm.pep517.scm.meta` | دالة |
| `بدم_بيب_517_سكم_هج_بارس_فيرسيون` | `pdm.pep517.scm.hg_parse_version` | دالة |
| `بدم_بيب_517_سكم_هج_جلب_جراف_ديستانك` | `pdm.pep517.scm.hg_get_graph_distance` | دالة |
| `بدم_بيب_517_فاليداتور_فاليدات_بيب_621` | `pdm.pep517.validator.validate_pep621` | دالة |
| `بدم_بيب_517_فيرسيون_ديناميك_فيرسيون` | `pdm.pep517.version.DynamicVersion` | دالة |
| `بدم_بيب_517_فيرسيون_ديناميك_فيرسيون_فروم_تومل` | `pdm.pep517.version.DynamicVersion.from_toml` | دالة |
| `بدم_بيب_517_فيرسيون_ديناميك_فيرسيون_يفالوات_ين_بروجيكت` | `pdm.pep517.version.DynamicVersion.evaluate_in_project` | دالة |
| `بدم_بيب_517_ليسينس_جلب_ليسينسينج` | `pdm.pep517.license.get_licensing` | دالة |
| `بدم_بيب_517_ليسينس_نورماليز_يكسبريسيون` | `pdm.pep517.license.normalize_expression` | دالة |
| `بدم_بيب_517_ماكوسكس_بلاتفورم_اقرأ_بيانات` | `pdm.pep517.macosx_platform.read_data` | دالة |
| `بدم_بيب_517_ماكوسكس_بلاتفورم_اقرأ_ماتش_هيدير` | `pdm.pep517.macosx_platform.read_mach_header` | دالة |
| `بدم_بيب_517_ماكوسكس_بلاتفورم_بارس_فيرسيون` | `pdm.pep517.macosx_platform.parse_version` | دالة |
| `بدم_بيب_517_ماكوسكس_بلاتفورم_جلب_أساس_كلاس_اند_ماجيك_رقم` | `pdm.pep517.macosx_platform.get_base_class_and_magic_number` | دالة |
| `بدم_بيب_517_ماكوسكس_بلاتفورم_سواب_32` | `pdm.pep517.macosx_platform.swap32` | دالة |
| `بدم_بيب_517_ماكوسكس_بلاتفورم_كالكولات_ماكوسكس_بلاتفورم_تاج` | `pdm.pep517.macosx_platform.calculate_macosx_platform_tag` | دالة |
| `بدم_بيب_517_ماكوسكس_بلاتفورم_يكستراكت_ماكوسكس_أدنى_سيستيم_فيرسيون` | `pdm.pep517.macosx_platform.extract_macosx_min_system_version` | دالة |
| `بدم_بيب_517_ميتاداتا_إعداد` | `pdm.pep517.metadata.Config` | دالة |
| `بدم_بيب_517_ميتاداتا_ميتا_فيلد` | `pdm.pep517.metadata.MetaField` | دالة |
| `بدم_بيب_517_ميتاداتا_ميتاداتا` | `pdm.pep517.metadata.Metadata` | دالة |
| `بدم_بيب_517_ميتاداتا_ميتاداتا_اوثور` | `pdm.pep517.metadata.Metadata.author` | دالة |
| `بدم_بيب_517_ميتاداتا_ميتاداتا_اوثور_يميل` | `pdm.pep517.metadata.Metadata.author_email` | دالة |
| `بدم_بيب_517_ميتاداتا_ميتاداتا_بروجيكت_ورلس` | `pdm.pep517.metadata.Metadata.project_urls` | دالة |
| `بدم_بيب_517_ميتاداتا_ميتاداتا_ديبيندينسيس` | `pdm.pep517.metadata.Metadata.dependencies` | دالة |
| `بدم_بيب_517_ميتاداتا_ميتاداتا_ديسكريبتيون` | `pdm.pep517.metadata.Metadata.description` | دالة |
| `بدم_بيب_517_ميتاداتا_ميتاداتا_ديناميك` | `pdm.pep517.metadata.Metadata.dynamic` | دالة |
| `بدم_بيب_517_ميتاداتا_ميتاداتا_ريدم` | `pdm.pep517.metadata.Metadata.readme` | دالة |
| `بدم_بيب_517_ميتاداتا_ميتاداتا_فاليدات` | `pdm.pep517.metadata.Metadata.validate` | دالة |
| `بدم_بيب_517_ميتاداتا_ميتاداتا_كونفيرت_باكاج_باثس` | `pdm.pep517.metadata.Metadata.convert_package_paths` | دالة |
| `بدم_بيب_517_ميتاداتا_ميتاداتا_كيوردس` | `pdm.pep517.metadata.Metadata.keywords` | دالة |
| `بدم_بيب_517_ميتاداتا_ميتاداتا_لونج_ديسكريبتيون` | `pdm.pep517.metadata.Metadata.long_description` | دالة |
| `بدم_بيب_517_ميتاداتا_ميتاداتا_لونج_ديسكريبتيون_كونتينت_نوع` | `pdm.pep517.metadata.Metadata.long_description_content_type` | دالة |
| `بدم_بيب_517_ميتاداتا_ميتاداتا_مينتينير` | `pdm.pep517.metadata.Metadata.maintainer` | دالة |
| `بدم_بيب_517_ميتاداتا_ميتاداتا_مينتينير_يميل` | `pdm.pep517.metadata.Metadata.maintainer_email` | دالة |
| `بدم_بيب_517_ميتاداتا_ميتاداتا_وبتيونال_ديبيندينسيس` | `pdm.pep517.metadata.Metadata.optional_dependencies` | دالة |
| `بدم_بيب_517_وتيلس_إلى_فيلينام` | `pdm.pep517.utils.to_filename` | دالة |
| `بدم_بيب_517_وتيلس_جد_باكاجيس_تكرار` | `pdm.pep517.utils.find_packages_iter` | دالة |
| `بدم_بيب_517_وتيلس_جلب_ابي_تاج` | `pdm.pep517.utils.get_abi_tag` | دالة |
| `بدم_بيب_517_وتيلس_جلب_بلاتفورم` | `pdm.pep517.utils.get_platform` | دالة |
| `بدم_بيب_517_وتيلس_جلب_علم` | `pdm.pep517.utils.get_flag` | دالة |
| `بدم_بيب_517_وتيلس_ساف_اسم` | `pdm.pep517.utils.safe_name` | دالة |
| `بدم_بيب_517_وتيلس_ساف_فيرسيون` | `pdm.pep517.utils.safe_version` | دالة |
| `بدم_بيب_517_وتيلس_كد` | `pdm.pep517.utils.cd` | دالة |
| `بدم_بيب_517_وتيلس_ميرج_ماركير` | `pdm.pep517.utils.merge_marker` | دالة |
| `بدم_بيب_517_وتيلس_نورماليز_مسار` | `pdm.pep517.utils.normalize_path` | دالة |
| `بدم_بيب_517_وتيلس_هل_بيثون_باكاج` | `pdm.pep517.utils.is_python_package` | دالة |
| `بدم_بيب_517_وتيلس_هل_ريلاتيف_مسار` | `pdm.pep517.utils.is_relative_path` | دالة |
| `بدم_بيب_517_وتيلس_يكسباند_فارس` | `pdm.pep517.utils.expand_vars` | دالة |
| `بدم_بيب_517_وهيل_ريكورد_ينتري` | `pdm.pep517.wheel.RecordEntry` | دالة |
| `بدم_بيب_517_وهيل_وهيل_بويلدير` | `pdm.pep517.wheel.WheelBuilder` | دالة |
| `بدم_بيب_517_وهيل_وهيل_بويلدير_بويلد` | `pdm.pep517.wheel.WheelBuilder.build` | دالة |
| `بدم_بيب_517_وهيل_وهيل_ملف_ينتري` | `pdm.pep517.wheel.WheelFileEntry` | دالة |
| `بدم_بيب_517_وهيل_وهيل_ملف_ينتري_افتح` | `pdm.pep517.wheel.WheelFileEntry.open` | دالة |
| `بدم_بيب_517_وهيل_وهيل_ملف_ينتري_بويلد_زيبينفو` | `pdm.pep517.wheel.WheelFileEntry.build_zipinfo` | دالة |
| `بدم_بيب_517_وهيل_وهيل_نص_ينتري` | `pdm.pep517.wheel.WheelStringEntry` | دالة |
| `بدم_بيب_517_وهيل_وهيل_نص_ينتري_افتح` | `pdm.pep517.wheel.WheelStringEntry.open` | دالة |
| `بدم_بيب_517_وهيل_وهيل_نص_ينتري_نص_افتح` | `pdm.pep517.wheel.WheelStringEntry.text_open` | دالة |
| `بدم_بيب_517_وهيل_وهيل_ينتري` | `pdm.pep517.wheel.WheelEntry` | دالة |
| `بدم_بيب_517_وهيل_وهيل_ينتري_افتح` | `pdm.pep517.wheel.WheelEntry.open` | دالة |
| `بدم_بيب_517_وهيل_وهيل_ينتري_اكتب_إلى_اضمم` | `pdm.pep517.wheel.WheelEntry.write_to_zip` | دالة |
| `بدم_بيب_517_وهيل_وهيل_ينتري_بويلد_زيبينفو` | `pdm.pep517.wheel.WheelEntry.build_zipinfo` | دالة |
| `بدم_بيب_517_يديتابل_يديتابل_بروجيكت` | `pdm.pep517.editable.EditableProject` | دالة |
| `بدم_بيب_517_يديتابل_يديتابل_بروجيكت_أضف_إلى_مسار` | `pdm.pep517.editable.EditableProject.add_to_path` | دالة |
| `بدم_بيب_517_يديتابل_يديتابل_بروجيكت_بث_ملف` | `pdm.pep517.editable.EditableProject.pth_file` | دالة |
| `بدم_بيب_517_يديتابل_يديتابل_بروجيكت_بوتستراب_ملف` | `pdm.pep517.editable.EditableProject.bootstrap_file` | دالة |
| `بدم_بيب_517_يديتابل_يديتابل_بروجيكت_ديبيندينسيس` | `pdm.pep517.editable.EditableProject.dependencies` | دالة |
| `بدم_بيب_517_يديتابل_يديتابل_بروجيكت_طبّق` | `pdm.pep517.editable.EditableProject.map` | دالة |
| `بدم_بيب_517_يديتابل_يديتابل_بروجيكت_فيليس` | `pdm.pep517.editable.EditableProject.files` | دالة |
| `بدم_بيب_517_يديتابل_يديتابل_بروجيكت_ماك_ابسولوت` | `pdm.pep517.editable.EditableProject.make_absolute` | دالة |
| `بدم_بيب_517_يديتابل_يديتابل_بويلدير` | `pdm.pep517.editable.EditableBuilder` | دالة |
| `بدم_بيب_517_يديتابل_يديتابل_بويلدير_جد_فيليس_إلى_أضف` | `pdm.pep517.editable.EditableBuilder.find_files_to_add` | دالة |
| `بدم_بيب_517_يكسيبتيونس_PDM_وارنينج` | `pdm.pep517.exceptions.PDMWarning` | دالة |
| `بدم_بيب_517_يكسيبتيونس_PEP_621_فاليداتيون_خطأ` | `pdm.pep517.exceptions.PEP621ValidationError` | دالة |
| `بدم_بيب_517_يكسيبتيونس_بروجيكت_خطأ` | `pdm.pep517.exceptions.ProjectError` | دالة |
| `بدم_بيب_517_يكسيبتيونس_بويلد_خطأ` | `pdm.pep517.exceptions.BuildError` | دالة |
| `بدم_بيب_517_يكسيبتيونس_ميتاداتا_خطأ` | `pdm.pep517.exceptions.MetadataError` | دالة |
| `بدم_بيب_517_أساس_OPEN_ريدم` | `pdm.pep517.base.OPEN_README` | ثابت |
| `بدم_بيب_517_أساس_SETUP_فورمات` | `pdm.pep517.base.SETUP_FORMAT` | ثابت |
| `بدم_بيب_517_أساس_ميتاداتا_BASE` | `pdm.pep517.base.METADATA_BASE` | ثابت |
| `بدم_بيب_517_ماكوسكس_بلاتفورم_CPU_TYPE_ARM64` | `pdm.pep517.macosx_platform.CPU_TYPE_ARM64` | ثابت |
| `بدم_بيب_517_ماكوسكس_بلاتفورم_FAT_CIGAM` | `pdm.pep517.macosx_platform.FAT_CIGAM` | ثابت |
| `بدم_بيب_517_ماكوسكس_بلاتفورم_FAT_CIGAM_64` | `pdm.pep517.macosx_platform.FAT_CIGAM_64` | ثابت |
| `بدم_بيب_517_ماكوسكس_بلاتفورم_FAT_MAGIC` | `pdm.pep517.macosx_platform.FAT_MAGIC` | ثابت |
| `بدم_بيب_517_ماكوسكس_بلاتفورم_FAT_MAGIC_64` | `pdm.pep517.macosx_platform.FAT_MAGIC_64` | ثابت |
| `بدم_بيب_517_ماكوسكس_بلاتفورم_LC_BUILD_فيرسيون` | `pdm.pep517.macosx_platform.LC_BUILD_VERSION` | ثابت |
| `بدم_بيب_517_ماكوسكس_بلاتفورم_LC_فيرسيون_MIN_ماكوسكس` | `pdm.pep517.macosx_platform.LC_VERSION_MIN_MACOSX` | ثابت |
| `بدم_بيب_517_ماكوسكس_بلاتفورم_MH_CIGAM` | `pdm.pep517.macosx_platform.MH_CIGAM` | ثابت |
| `بدم_بيب_517_ماكوسكس_بلاتفورم_MH_CIGAM_64` | `pdm.pep517.macosx_platform.MH_CIGAM_64` | ثابت |
| `بدم_بيب_517_ماكوسكس_بلاتفورم_MH_MAGIC` | `pdm.pep517.macosx_platform.MH_MAGIC` | ثابت |
| `بدم_بيب_517_ماكوسكس_بلاتفورم_MH_MAGIC_64` | `pdm.pep517.macosx_platform.MH_MAGIC_64` | ثابت |
| `بدم_بيب_517_ماكوسكس_بلاتفورم_TYPE_تشيكينج` | `pdm.pep517.macosx_platform.TYPE_CHECKING` | ثابت |
| `بدم_بيب_517_ميتاداتا_ميتاداتا_افتراضي_ينكودينج` | `pdm.pep517.metadata.Metadata.DEFAULT_ENCODING` | ثابت |
| `بدم_بيب_517_وهيل_PY_ليميتيد_API_باتيرن` | `pdm.pep517.wheel.PY_LIMITED_API_PATTERN` | ثابت |
| `بدم_بيب_517_وهيل_WHEEL_FILE_فورمات` | `pdm.pep517.wheel.WHEEL_FILE_FORMAT` | ثابت |
