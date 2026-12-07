"""مولّد تلقائياً — مكتبة pdm_pep517 لـ APL.

مكتبة pdm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pdm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PDM_PEP517_FUNCS = {
    "بدم_بيب_517_أساس_بويلدير": "pdm.pep517.base.Builder",
    "بدم_بيب_517_أساس_بويلدير_بويلد": "pdm.pep517.base.Builder.build",
    "بدم_بيب_517_أساس_بويلدير_جد_فيليس_إلى_أضف": "pdm.pep517.base.Builder.find_files_to_add",
    "بدم_بيب_517_أساس_بويلدير_جد_ليسينس_فيليس": "pdm.pep517.base.Builder.find_license_files",
    "بدم_بيب_517_أساس_بويلدير_فورمات_بكجينفو": "pdm.pep517.base.Builder.format_pkginfo",
    "بدم_بيب_517_أساس_بويلدير_فورمات_سيتوب_بي": "pdm.pep517.base.Builder.format_setup_py",
    "بدم_بيب_517_أساس_بويلدير_ينسور_سيتوب_بي": "pdm.pep517.base.Builder.ensure_setup_py",
    "بدم_بيب_517_أساس_هل_سام_ور_ديسيندانت_مسار": "pdm.pep517.base.is_same_or_descendant_path",
    "بدم_بيب_517_ابي_بريبار_ميتاداتا_فور_بويلد_وهيل": "pdm.pep517.api.prepare_metadata_for_build_wheel",
    "بدم_بيب_517_ابي_بريبار_ميتاداتا_فور_بويلد_يديتابل": "pdm.pep517.api.prepare_metadata_for_build_editable",
    "بدم_بيب_517_ابي_بويلد_سديست": "pdm.pep517.api.build_sdist",
    "بدم_بيب_517_ابي_بويلد_وهيل": "pdm.pep517.api.build_wheel",
    "بدم_بيب_517_ابي_بويلد_يديتابل": "pdm.pep517.api.build_editable",
    "بدم_بيب_517_ابي_جلب_ريكويريس_فور_بويلد_سديست": "pdm.pep517.api.get_requires_for_build_sdist",
    "بدم_بيب_517_ابي_جلب_ريكويريس_فور_بويلد_وهيل": "pdm.pep517.api.get_requires_for_build_wheel",
    "بدم_بيب_517_سديست_سديست_بويلدير": "pdm.pep517.sdist.SdistBuilder",
    "بدم_بيب_517_سديست_سديست_بويلدير_بويلد": "pdm.pep517.sdist.SdistBuilder.build",
    "بدم_بيب_517_سديست_كلين_تارينفو": "pdm.pep517.sdist.clean_tarinfo",
    "بدم_بيب_517_سديست_نورماليز_ملف_بيرميسيونس": "pdm.pep517.sdist.normalize_file_permissions",
    "بدم_بيب_517_سكم_تاج_إلى_فيرسيون": "pdm.pep517.scm.tag_to_version",
    "بدم_بيب_517_سكم_تاجس_إلى_فيرسيونس": "pdm.pep517.scm.tags_to_versions",
    "بدم_بيب_517_سكم_جلب_فيرسيون_فروم_سكم": "pdm.pep517.scm.get_version_from_scm",
    "بدم_بيب_517_سكم_جلب_لاتيست_نورماليزابل_تاج": "pdm.pep517.scm.get_latest_normalizable_tag",
    "بدم_بيب_517_سكم_جويس_التالي_فيرسيون": "pdm.pep517.scm.guess_next_version",
    "بدم_بيب_517_سكم_جيت_بارس_فيرسيون": "pdm.pep517.scm.git_parse_version",
    "بدم_بيب_517_سكم_فورمات_فيرسيون": "pdm.pep517.scm.format_version",
    "بدم_بيب_517_سكم_فيرسيون_معلومات": "pdm.pep517.scm.VersionInfo",
    "بدم_بيب_517_سكم_ميتا": "pdm.pep517.scm.meta",
    "بدم_بيب_517_سكم_هج_بارس_فيرسيون": "pdm.pep517.scm.hg_parse_version",
    "بدم_بيب_517_سكم_هج_جلب_جراف_ديستانك": "pdm.pep517.scm.hg_get_graph_distance",
    "بدم_بيب_517_فاليداتور_فاليدات_بيب_621": "pdm.pep517.validator.validate_pep621",
    "بدم_بيب_517_فيرسيون_ديناميك_فيرسيون": "pdm.pep517.version.DynamicVersion",
    "بدم_بيب_517_فيرسيون_ديناميك_فيرسيون_فروم_تومل": "pdm.pep517.version.DynamicVersion.from_toml",
    "بدم_بيب_517_فيرسيون_ديناميك_فيرسيون_يفالوات_ين_بروجيكت": "pdm.pep517.version.DynamicVersion.evaluate_in_project",
    "بدم_بيب_517_ليسينس_جلب_ليسينسينج": "pdm.pep517.license.get_licensing",
    "بدم_بيب_517_ليسينس_نورماليز_يكسبريسيون": "pdm.pep517.license.normalize_expression",
    "بدم_بيب_517_ماكوسكس_بلاتفورم_اقرأ_بيانات": "pdm.pep517.macosx_platform.read_data",
    "بدم_بيب_517_ماكوسكس_بلاتفورم_اقرأ_ماتش_هيدير": "pdm.pep517.macosx_platform.read_mach_header",
    "بدم_بيب_517_ماكوسكس_بلاتفورم_بارس_فيرسيون": "pdm.pep517.macosx_platform.parse_version",
    "بدم_بيب_517_ماكوسكس_بلاتفورم_جلب_أساس_كلاس_اند_ماجيك_رقم": "pdm.pep517.macosx_platform.get_base_class_and_magic_number",
    "بدم_بيب_517_ماكوسكس_بلاتفورم_سواب_32": "pdm.pep517.macosx_platform.swap32",
    "بدم_بيب_517_ماكوسكس_بلاتفورم_كالكولات_ماكوسكس_بلاتفورم_تاج": "pdm.pep517.macosx_platform.calculate_macosx_platform_tag",
    "بدم_بيب_517_ماكوسكس_بلاتفورم_يكستراكت_ماكوسكس_أدنى_سيستيم_فيرسيون": "pdm.pep517.macosx_platform.extract_macosx_min_system_version",
    "بدم_بيب_517_ميتاداتا_إعداد": "pdm.pep517.metadata.Config",
    "بدم_بيب_517_ميتاداتا_ميتا_فيلد": "pdm.pep517.metadata.MetaField",
    "بدم_بيب_517_ميتاداتا_ميتاداتا": "pdm.pep517.metadata.Metadata",
    "بدم_بيب_517_ميتاداتا_ميتاداتا_اوثور": "pdm.pep517.metadata.Metadata.author",
    "بدم_بيب_517_ميتاداتا_ميتاداتا_اوثور_يميل": "pdm.pep517.metadata.Metadata.author_email",
    "بدم_بيب_517_ميتاداتا_ميتاداتا_بروجيكت_ورلس": "pdm.pep517.metadata.Metadata.project_urls",
    "بدم_بيب_517_ميتاداتا_ميتاداتا_ديبيندينسيس": "pdm.pep517.metadata.Metadata.dependencies",
    "بدم_بيب_517_ميتاداتا_ميتاداتا_ديسكريبتيون": "pdm.pep517.metadata.Metadata.description",
    "بدم_بيب_517_ميتاداتا_ميتاداتا_ديناميك": "pdm.pep517.metadata.Metadata.dynamic",
    "بدم_بيب_517_ميتاداتا_ميتاداتا_ريدم": "pdm.pep517.metadata.Metadata.readme",
    "بدم_بيب_517_ميتاداتا_ميتاداتا_فاليدات": "pdm.pep517.metadata.Metadata.validate",
    "بدم_بيب_517_ميتاداتا_ميتاداتا_كونفيرت_باكاج_باثس": "pdm.pep517.metadata.Metadata.convert_package_paths",
    "بدم_بيب_517_ميتاداتا_ميتاداتا_كيوردس": "pdm.pep517.metadata.Metadata.keywords",
    "بدم_بيب_517_ميتاداتا_ميتاداتا_لونج_ديسكريبتيون": "pdm.pep517.metadata.Metadata.long_description",
    "بدم_بيب_517_ميتاداتا_ميتاداتا_لونج_ديسكريبتيون_كونتينت_نوع": "pdm.pep517.metadata.Metadata.long_description_content_type",
    "بدم_بيب_517_ميتاداتا_ميتاداتا_مينتينير": "pdm.pep517.metadata.Metadata.maintainer",
    "بدم_بيب_517_ميتاداتا_ميتاداتا_مينتينير_يميل": "pdm.pep517.metadata.Metadata.maintainer_email",
    "بدم_بيب_517_ميتاداتا_ميتاداتا_وبتيونال_ديبيندينسيس": "pdm.pep517.metadata.Metadata.optional_dependencies",
    "بدم_بيب_517_وتيلس_إلى_فيلينام": "pdm.pep517.utils.to_filename",
    "بدم_بيب_517_وتيلس_جد_باكاجيس_تكرار": "pdm.pep517.utils.find_packages_iter",
    "بدم_بيب_517_وتيلس_جلب_ابي_تاج": "pdm.pep517.utils.get_abi_tag",
    "بدم_بيب_517_وتيلس_جلب_بلاتفورم": "pdm.pep517.utils.get_platform",
    "بدم_بيب_517_وتيلس_جلب_علم": "pdm.pep517.utils.get_flag",
    "بدم_بيب_517_وتيلس_ساف_اسم": "pdm.pep517.utils.safe_name",
    "بدم_بيب_517_وتيلس_ساف_فيرسيون": "pdm.pep517.utils.safe_version",
    "بدم_بيب_517_وتيلس_كد": "pdm.pep517.utils.cd",
    "بدم_بيب_517_وتيلس_ميرج_ماركير": "pdm.pep517.utils.merge_marker",
    "بدم_بيب_517_وتيلس_نورماليز_مسار": "pdm.pep517.utils.normalize_path",
    "بدم_بيب_517_وتيلس_هل_بيثون_باكاج": "pdm.pep517.utils.is_python_package",
    "بدم_بيب_517_وتيلس_هل_ريلاتيف_مسار": "pdm.pep517.utils.is_relative_path",
    "بدم_بيب_517_وتيلس_يكسباند_فارس": "pdm.pep517.utils.expand_vars",
    "بدم_بيب_517_وهيل_ريكورد_ينتري": "pdm.pep517.wheel.RecordEntry",
    "بدم_بيب_517_وهيل_وهيل_بويلدير": "pdm.pep517.wheel.WheelBuilder",
    "بدم_بيب_517_وهيل_وهيل_بويلدير_بويلد": "pdm.pep517.wheel.WheelBuilder.build",
    "بدم_بيب_517_وهيل_وهيل_ملف_ينتري": "pdm.pep517.wheel.WheelFileEntry",
    "بدم_بيب_517_وهيل_وهيل_ملف_ينتري_افتح": "pdm.pep517.wheel.WheelFileEntry.open",
    "بدم_بيب_517_وهيل_وهيل_ملف_ينتري_بويلد_زيبينفو": "pdm.pep517.wheel.WheelFileEntry.build_zipinfo",
    "بدم_بيب_517_وهيل_وهيل_نص_ينتري": "pdm.pep517.wheel.WheelStringEntry",
    "بدم_بيب_517_وهيل_وهيل_نص_ينتري_افتح": "pdm.pep517.wheel.WheelStringEntry.open",
    "بدم_بيب_517_وهيل_وهيل_نص_ينتري_نص_افتح": "pdm.pep517.wheel.WheelStringEntry.text_open",
    "بدم_بيب_517_وهيل_وهيل_ينتري": "pdm.pep517.wheel.WheelEntry",
    "بدم_بيب_517_وهيل_وهيل_ينتري_افتح": "pdm.pep517.wheel.WheelEntry.open",
    "بدم_بيب_517_وهيل_وهيل_ينتري_اكتب_إلى_اضمم": "pdm.pep517.wheel.WheelEntry.write_to_zip",
    "بدم_بيب_517_وهيل_وهيل_ينتري_بويلد_زيبينفو": "pdm.pep517.wheel.WheelEntry.build_zipinfo",
    "بدم_بيب_517_يديتابل_يديتابل_بروجيكت": "pdm.pep517.editable.EditableProject",
    "بدم_بيب_517_يديتابل_يديتابل_بروجيكت_أضف_إلى_مسار": "pdm.pep517.editable.EditableProject.add_to_path",
    "بدم_بيب_517_يديتابل_يديتابل_بروجيكت_بث_ملف": "pdm.pep517.editable.EditableProject.pth_file",
    "بدم_بيب_517_يديتابل_يديتابل_بروجيكت_بوتستراب_ملف": "pdm.pep517.editable.EditableProject.bootstrap_file",
    "بدم_بيب_517_يديتابل_يديتابل_بروجيكت_ديبيندينسيس": "pdm.pep517.editable.EditableProject.dependencies",
    "بدم_بيب_517_يديتابل_يديتابل_بروجيكت_طبّق": "pdm.pep517.editable.EditableProject.map",
    "بدم_بيب_517_يديتابل_يديتابل_بروجيكت_فيليس": "pdm.pep517.editable.EditableProject.files",
    "بدم_بيب_517_يديتابل_يديتابل_بروجيكت_ماك_ابسولوت": "pdm.pep517.editable.EditableProject.make_absolute",
    "بدم_بيب_517_يديتابل_يديتابل_بويلدير": "pdm.pep517.editable.EditableBuilder",
    "بدم_بيب_517_يديتابل_يديتابل_بويلدير_جد_فيليس_إلى_أضف": "pdm.pep517.editable.EditableBuilder.find_files_to_add",
    "بدم_بيب_517_يكسيبتيونس_PDM_وارنينج": "pdm.pep517.exceptions.PDMWarning",
    "بدم_بيب_517_يكسيبتيونس_PEP_621_فاليداتيون_خطأ": "pdm.pep517.exceptions.PEP621ValidationError",
    "بدم_بيب_517_يكسيبتيونس_بروجيكت_خطأ": "pdm.pep517.exceptions.ProjectError",
    "بدم_بيب_517_يكسيبتيونس_بويلد_خطأ": "pdm.pep517.exceptions.BuildError",
    "بدم_بيب_517_يكسيبتيونس_ميتاداتا_خطأ": "pdm.pep517.exceptions.MetadataError",
}

PDM_PEP517_CONSTS = {
    "بدم_بيب_517_أساس_OPEN_ريدم": "pdm.pep517.base.OPEN_README",
    "بدم_بيب_517_أساس_SETUP_فورمات": "pdm.pep517.base.SETUP_FORMAT",
    "بدم_بيب_517_أساس_ميتاداتا_BASE": "pdm.pep517.base.METADATA_BASE",
    "بدم_بيب_517_ماكوسكس_بلاتفورم_CPU_TYPE_ARM64": "pdm.pep517.macosx_platform.CPU_TYPE_ARM64",
    "بدم_بيب_517_ماكوسكس_بلاتفورم_FAT_CIGAM": "pdm.pep517.macosx_platform.FAT_CIGAM",
    "بدم_بيب_517_ماكوسكس_بلاتفورم_FAT_CIGAM_64": "pdm.pep517.macosx_platform.FAT_CIGAM_64",
    "بدم_بيب_517_ماكوسكس_بلاتفورم_FAT_MAGIC": "pdm.pep517.macosx_platform.FAT_MAGIC",
    "بدم_بيب_517_ماكوسكس_بلاتفورم_FAT_MAGIC_64": "pdm.pep517.macosx_platform.FAT_MAGIC_64",
    "بدم_بيب_517_ماكوسكس_بلاتفورم_LC_BUILD_فيرسيون": "pdm.pep517.macosx_platform.LC_BUILD_VERSION",
    "بدم_بيب_517_ماكوسكس_بلاتفورم_LC_فيرسيون_MIN_ماكوسكس": "pdm.pep517.macosx_platform.LC_VERSION_MIN_MACOSX",
    "بدم_بيب_517_ماكوسكس_بلاتفورم_MH_CIGAM": "pdm.pep517.macosx_platform.MH_CIGAM",
    "بدم_بيب_517_ماكوسكس_بلاتفورم_MH_CIGAM_64": "pdm.pep517.macosx_platform.MH_CIGAM_64",
    "بدم_بيب_517_ماكوسكس_بلاتفورم_MH_MAGIC": "pdm.pep517.macosx_platform.MH_MAGIC",
    "بدم_بيب_517_ماكوسكس_بلاتفورم_MH_MAGIC_64": "pdm.pep517.macosx_platform.MH_MAGIC_64",
    "بدم_بيب_517_ماكوسكس_بلاتفورم_TYPE_تشيكينج": "pdm.pep517.macosx_platform.TYPE_CHECKING",
    "بدم_بيب_517_ميتاداتا_ميتاداتا_افتراضي_ينكودينج": "pdm.pep517.metadata.Metadata.DEFAULT_ENCODING",
    "بدم_بيب_517_وهيل_PY_ليميتيد_API_باتيرن": "pdm.pep517.wheel.PY_LIMITED_API_PATTERN",
    "بدم_بيب_517_وهيل_WHEEL_FILE_فورمات": "pdm.pep517.wheel.WHEEL_FILE_FORMAT",
}

IMPORT_MODULES = ['pdm', 'pdm.pep517.api', 'pdm.pep517.base', 'pdm.pep517.editable', 'pdm.pep517.exceptions', 'pdm.pep517.license', 'pdm.pep517.macosx_platform', 'pdm.pep517.metadata', 'pdm.pep517.scm', 'pdm.pep517.sdist', 'pdm.pep517.utils', 'pdm.pep517.validator', 'pdm.pep517.version', 'pdm.pep517.wheel']
IMPORT_CHECK = r"(?<![\w.])(?:pdm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PDM_PEP517_HELP = [
    "# pdm_pep517 - مكتبة pdm للغة APL",
]

_PDM_PEP517_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pdm_pep517_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PDM_PEP517_CONSTS:
        return PDM_PEP517_CONSTS[word]
    if word in PDM_PEP517_FUNCS:
        return PDM_PEP517_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PDM_PEP517_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PDM_PEP517_TOKEN.sub(_pdm_pep517_replace, text)
