"""مولّد تلقائياً — مكتبة bigquery_schema_generator لـ APL.

مكتبة bigquery_schema_generator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bigquery_schema_generator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BIGQUERY_SCHEMA_GENERATOR_FUNCS = {
    "بيجكويري_ستشيما_جينيراتور_انونيميز_انونيميزير": "bigquery_schema_generator.anonymize.Anonymizer",
    "بيجكويري_ستشيما_جينيراتور_انونيميز_انونيميزير_انونيميز_قائمة": "bigquery_schema_generator.anonymize.Anonymizer.anonymize_list",
    "بيجكويري_ستشيما_جينيراتور_انونيميز_انونيميزير_انونيميز_قاموس": "bigquery_schema_generator.anonymize.Anonymizer.anonymize_dict",
    "بيجكويري_ستشيما_جينيراتور_انونيميز_انونيميزير_انونيميز_قيمة": "bigquery_schema_generator.anonymize.Anonymizer.anonymize_value",
    "بيجكويري_ستشيما_جينيراتور_انونيميز_انونيميزير_انونيميز_ملف": "bigquery_schema_generator.anonymize.Anonymizer.anonymize_file",
    "بيجكويري_ستشيما_جينيراتور_انونيميز_انونيميزير_سجل_خطأ": "bigquery_schema_generator.anonymize.Anonymizer.log_error",
    "بيجكويري_ستشيما_جينيراتور_انونيميز_انونيميزير_شغّل": "bigquery_schema_generator.anonymize.Anonymizer.run",
    "بيجكويري_ستشيما_جينيراتور_انونيميز_مين": "bigquery_schema_generator.anonymize.main",
    "بيجكويري_ستشيما_جينيراتور_انونيميز_ينكريمينت_انون_مفتاح": "bigquery_schema_generator.anonymize.increment_anon_key",
    "بيجكويري_ستشيما_جينيراتور_جينيرات_ستشيما_اقرأ_يكسيستينج_ستشيما_فروم_ملف": "bigquery_schema_generator.generate_schema.read_existing_schema_from_file",
    "بيجكويري_ستشيما_جينيراتور_جينيرات_ستشيما_بق_ستشيما_إلى_طبّق": "bigquery_schema_generator.generate_schema.bq_schema_to_map",
    "بيجكويري_ستشيما_جينيراتور_جينيرات_ستشيما_بق_ستشيما_فيلد_إلى_ينتري": "bigquery_schema_generator.generate_schema.bq_schema_field_to_entry",
    "بيجكويري_ستشيما_جينيراتور_جينيرات_ستشيما_بق_نوع_إلى_ينتري_نوع": "bigquery_schema_generator.generate_schema.bq_type_to_entry_type",
    "بيجكويري_ستشيما_جينيراتور_جينيرات_ستشيما_جسون_ريدير": "bigquery_schema_generator.generate_schema.json_reader",
    "بيجكويري_ستشيما_جينيراتور_جينيرات_ستشيما_جسون_فول_مسار": "bigquery_schema_generator.generate_schema.json_full_path",
    "بيجكويري_ستشيما_جينيراتور_جينيرات_ستشيما_ستشيما_جينيراتور": "bigquery_schema_generator.generate_schema.SchemaGenerator",
    "بيجكويري_ستشيما_جينيراتور_جينيرات_ستشيما_ستشيما_جينيراتور_جلب_ستشيما_ينتري": "bigquery_schema_generator.generate_schema.SchemaGenerator.get_schema_entry",
    "بيجكويري_ستشيما_جينيراتور_جينيرات_ستشيما_ستشيما_جينيراتور_ديدوك_ستشيما": "bigquery_schema_generator.generate_schema.SchemaGenerator.deduce_schema",
    "بيجكويري_ستشيما_جينيراتور_جينيرات_ستشيما_ستشيما_جينيراتور_ديدوك_ستشيما_فور_ريكورد": "bigquery_schema_generator.generate_schema.SchemaGenerator.deduce_schema_for_record",
    "بيجكويري_ستشيما_جينيراتور_جينيرات_ستشيما_ستشيما_جينيراتور_سانيتيز_اسم": "bigquery_schema_generator.generate_schema.SchemaGenerator.sanitize_name",
    "بيجكويري_ستشيما_جينيراتور_جينيرات_ستشيما_ستشيما_جينيراتور_سجل_خطأ": "bigquery_schema_generator.generate_schema.SchemaGenerator.log_error",
    "بيجكويري_ستشيما_جينيراتور_جينيرات_ستشيما_ستشيما_جينيراتور_سطّح_ستشيما": "bigquery_schema_generator.generate_schema.SchemaGenerator.flatten_schema",
    "بيجكويري_ستشيما_جينيراتور_جينيرات_ستشيما_ستشيما_جينيراتور_شغّل": "bigquery_schema_generator.generate_schema.SchemaGenerator.run",
    "بيجكويري_ستشيما_جينيراتور_جينيرات_ستشيما_ستشيما_جينيراتور_ميرج_ستشيما_ينتري": "bigquery_schema_generator.generate_schema.SchemaGenerator.merge_schema_entry",
    "بيجكويري_ستشيما_جينيراتور_جينيرات_ستشيما_ستشيما_جينيراتور_ميرج_نمط": "bigquery_schema_generator.generate_schema.SchemaGenerator.merge_mode",
    "بيجكويري_ستشيما_جينيراتور_جينيرات_ستشيما_ستشيما_جينيراتور_ينفير_اري_نوع": "bigquery_schema_generator.generate_schema.SchemaGenerator.infer_array_type",
    "بيجكويري_ستشيما_جينيراتور_جينيرات_ستشيما_ستشيما_جينيراتور_ينفير_بيجكويري_نوع": "bigquery_schema_generator.generate_schema.SchemaGenerator.infer_bigquery_type",
    "بيجكويري_ستشيما_جينيراتور_جينيرات_ستشيما_ستشيما_جينيراتور_ينفير_قيمة_نوع": "bigquery_schema_generator.generate_schema.SchemaGenerator.infer_value_type",
    "بيجكويري_ستشيما_جينيراتور_جينيرات_ستشيما_سطّح_ستشيما_طبّق": "bigquery_schema_generator.generate_schema.flatten_schema_map",
    "بيجكويري_ستشيما_جينيراتور_جينيرات_ستشيما_كونفيرت_نوع": "bigquery_schema_generator.generate_schema.convert_type",
    "بيجكويري_ستشيما_جينيراتور_جينيرات_ستشيما_مين": "bigquery_schema_generator.generate_schema.main",
    "بيجكويري_ستشيما_جينيراتور_جينيرات_ستشيما_هل_نص_نوع": "bigquery_schema_generator.generate_schema.is_string_type",
}

BIGQUERY_SCHEMA_GENERATOR_CONSTS = {
    "بيجكويري_ستشيما_جينيراتور_جينيرات_ستشيما_ستشيما_جينيراتور_ينتيجير_MAX_VALUE": "bigquery_schema_generator.generate_schema.SchemaGenerator.INTEGER_MAX_VALUE",
    "بيجكويري_ستشيما_جينيراتور_جينيرات_ستشيما_ستشيما_جينيراتور_ينتيجير_MIN_VALUE": "bigquery_schema_generator.generate_schema.SchemaGenerator.INTEGER_MIN_VALUE",
}

IMPORT_MODULES = ['bigquery_schema_generator', 'bigquery_schema_generator.anonymize', 'bigquery_schema_generator.generate_schema']
IMPORT_CHECK = r"(?<![\w.])(?:bigquery_schema_generator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BIGQUERY_SCHEMA_GENERATOR_HELP = [
    "# bigquery_schema_generator - مكتبة bigquery_schema_generator للغة APL",
]

_BIGQUERY_SCHEMA_GENERATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bigquery_schema_generator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BIGQUERY_SCHEMA_GENERATOR_CONSTS:
        return BIGQUERY_SCHEMA_GENERATOR_CONSTS[word]
    if word in BIGQUERY_SCHEMA_GENERATOR_FUNCS:
        return BIGQUERY_SCHEMA_GENERATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BIGQUERY_SCHEMA_GENERATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BIGQUERY_SCHEMA_GENERATOR_TOKEN.sub(_bigquery_schema_generator_replace, text)
