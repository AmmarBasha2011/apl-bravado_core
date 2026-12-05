"""مولّد تلقائياً — مكتبة bravado_core لـ APL.

مكتبة bravado_core للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bravado_core، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BRAVADO_CORE_FUNCS = {
    "برافادو_كور_استثناء_سواجير_خطأ": "bravado_core.exception.SwaggerError",
    "برافادو_كور_استثناء_سواجير_ستشيما_خطأ": "bravado_core.exception.SwaggerSchemaError",
    "برافادو_كور_استثناء_سواجير_سيكوريتي_فاليداتيون_خطأ": "bravado_core.exception.SwaggerSecurityValidationError",
    "برافادو_كور_استثناء_سواجير_فاليداتيون_خطأ": "bravado_core.exception.SwaggerValidationError",
    "برافادو_كور_استثناء_سواجير_مابينج_خطأ": "bravado_core.exception.SwaggerMappingError",
    "برافادو_كور_استثناء_ماتشينج_ريسبونس_نوت_فاوند": "bravado_core.exception.MatchingResponseNotFound",
    "برافادو_كور_استثناء_وراب_استثناء": "bravado_core.exception.wrap_exception",
    "برافادو_كور_بارام_أضف_ملف": "bravado_core.param.add_file",
    "برافادو_كور_بارام_بارام": "bravado_core.param.Param",
    "برافادو_كور_بارام_بارام_يملك_افتراضي": "bravado_core.param.Param.has_default",
    "برافادو_كور_بارام_جلب_بارام_نوع_سبيك": "bravado_core.param.get_param_type_spec",
    "برافادو_كور_بارام_سترينجيفي_بودي": "bravado_core.param.stringify_body",
    "برافادو_كور_بارام_كاست_ريكويست_بارام": "bravado_core.param.cast_request_param",
    "برافادو_كور_بارام_مارشال_بارام": "bravado_core.param.marshal_param",
    "برافادو_كور_بارام_مارشال_كوليكتيون_فورمات": "bravado_core.param.marshal_collection_format",
    "برافادو_كور_بارام_نص_إلى_بولين": "bravado_core.param.string_to_boolean",
    "برافادو_كور_بارام_ونمارشال_بارام": "bravado_core.param.unmarshal_param",
    "برافادو_كور_بارام_ونمارشال_كوليكتيون_فورمات": "bravado_core.param.unmarshal_collection_format",
    "برافادو_كور_بارام_ينكود_ريكويست_بارام": "bravado_core.param.encode_request_param",
    "برافادو_كور_دوكسترينج_إنشاء_بارام_دوكسترينج": "bravado_core.docstring.create_param_docstring",
    "برافادو_كور_دوكسترينج_إنشاء_وبيراتيون_دوكسترينج": "bravado_core.docstring.create_operation_docstring",
    "برافادو_كور_دوكسترينج_فورماتيد_نوع": "bravado_core.docstring.formatted_type",
    "برافادو_كور_دوكسترينج_وبيراتيون_دوكسترينج_غلاف": "bravado_core.docstring.operation_docstring_wrapper",
    "برافادو_كور_ريساورك_بويلد_ريساورسيس": "bravado_core.resource.build_resources",
    "برافادو_كور_ريساورك_ريساورك": "bravado_core.resource.Resource",
    "برافادو_كور_ريساورك_ريساورك_هل_يكوال": "bravado_core.resource.Resource.is_equal",
    "برافادو_كور_ريساورك_كونفيرت_مسار_إلى_ريساورك": "bravado_core.resource.convert_path_to_resource",
    "برافادو_كور_ريسبونس_اوتجوينج_ريسبونس": "bravado_core.response.OutgoingResponse",
    "برافادو_كور_ريسبونس_اوتجوينج_ريسبونس_جسون": "bravado_core.response.OutgoingResponse.json",
    "برافادو_كور_ريسبونس_جلب_ريسبونس_سبيك": "bravado_core.response.get_response_spec",
    "برافادو_كور_ريسبونس_فاليدات_ريسبونس": "bravado_core.response.validate_response",
    "برافادو_كور_ريسبونس_فاليدات_ريسبونس_بودي": "bravado_core.response.validate_response_body",
    "برافادو_كور_ريسبونس_فاليدات_ريسبونس_هيديرس": "bravado_core.response.validate_response_headers",
    "برافادو_كور_ريسبونس_ونمارشال_ريسبونس": "bravado_core.response.unmarshal_response",
    "برافادو_كور_ريسبونس_ينكومينج_ريسبونس": "bravado_core.response.IncomingResponse",
    "برافادو_كور_ريسبونس_ينكومينج_ريسبونس_جسون": "bravado_core.response.IncomingResponse.json",
    "برافادو_كور_ريكويست_ونمارشال_ريكويست": "bravado_core.request.unmarshal_request",
    "برافادو_كور_ريكويست_ينكومينج_ريكويست": "bravado_core.request.IncomingRequest",
    "برافادو_كور_ريكويست_ينكومينج_ريكويست_جسون": "bravado_core.request.IncomingRequest.json",
    "برافادو_كور_سبيك_باسيك_HTTP_فوتور": "bravado_core.spec.BasicHTTPFuture",
    "برافادو_كور_سبيك_باسيك_HTTP_فوتور_نتيجة": "bravado_core.spec.BasicHTTPFuture.result",
    "برافادو_كور_سبيك_باسيك_HTTP_كلينت": "bravado_core.spec.BasicHTTPClient",
    "برافادو_كور_سبيك_باسيك_HTTP_كلينت_ريكويست": "bravado_core.spec.BasicHTTPClient.request",
    "برافادو_كور_سبيك_بويلد_ابي_سيرفينج_ورل": "bravado_core.spec.build_api_serving_url",
    "برافادو_كور_سبيك_بويلد_هتب_هاندليرس": "bravado_core.spec.build_http_handlers",
    "برافادو_كور_سبيك_سبيك": "bravado_core.spec.Spec",
    "برافادو_كور_سبيك_سبيك_بويلد": "bravado_core.spec.Spec.build",
    "برافادو_كور_سبيك_سبيك_جلب_ريف_هاندليرس": "bravado_core.spec.Spec.get_ref_handlers",
    "برافادو_كور_سبيك_سبيك_جلب_فورمات": "bravado_core.spec.Spec.get_format",
    "برافادو_كور_سبيك_سبيك_جلب_وب_فور_ريكويست": "bravado_core.spec.Spec.get_op_for_request",
    "برافادو_كور_سبيك_سبيك_ديريف": "bravado_core.spec.Spec.deref",
    "برافادو_كور_سبيك_سبيك_ريجيستير_فورمات": "bravado_core.spec.Spec.register_format",
    "برافادو_كور_سبيك_سبيك_ريسولفير": "bravado_core.spec.Spec.resolver",
    "برافادو_كور_سبيك_سبيك_فروم_قاموس": "bravado_core.spec.Spec.from_dict",
    "برافادو_كور_سبيك_سبيك_فلاتينيد_سبيك": "bravado_core.spec.Spec.flattened_spec",
    "برافادو_كور_سبيك_سبيك_كلينت_سبيك_قاموس": "bravado_core.spec.Spec.client_spec_dict",
    "برافادو_كور_سبيك_سبيك_هل_يكوال": "bravado_core.spec.Spec.is_equal",
    "برافادو_كور_سبيك_فلاتينينج_فلاتينيد_سبيك": "bravado_core.spec_flattening.flattened_spec",
    "برافادو_كور_سبيك_هل_يامل": "bravado_core.spec.is_yaml",
    "برافادو_كور_ستشيما_جلب_افتراضي": "bravado_core.schema.get_default",
    "برافادو_كور_ستشيما_جلب_سبيك_فور_بروب": "bravado_core.schema.get_spec_for_prop",
    "برافادو_كور_ستشيما_جلب_فورمات": "bravado_core.schema.get_format",
    "برافادو_كور_ستشيما_جلب_نوع_فروم_ستشيما": "bravado_core.schema.get_type_from_schema",
    "برافادو_كور_ستشيما_كولابسيد_بروبيرتيس": "bravado_core.schema.collapsed_properties",
    "برافادو_كور_ستشيما_كولابسيد_ريكويريد": "bravado_core.schema.collapsed_required",
    "برافادو_كور_ستشيما_هاندل_نول_قيمة": "bravado_core.schema.handle_null_value",
    "برافادو_كور_ستشيما_هل_بارام_سبيك": "bravado_core.schema.is_param_spec",
    "برافادو_كور_ستشيما_هل_بروب_نولابل": "bravado_core.schema.is_prop_nullable",
    "برافادو_كور_ستشيما_هل_ريف": "bravado_core.schema.is_ref",
    "برافادو_كور_ستشيما_هل_ريكويريد": "bravado_core.schema.is_required",
    "برافادو_كور_ستشيما_هل_قائمة_ليك": "bravado_core.schema.is_list_like",
    "برافادو_كور_ستشيما_هل_قاموس_ليك": "bravado_core.schema.is_dict_like",
    "برافادو_كور_ستشيما_يملك_افتراضي": "bravado_core.schema.has_default",
    "برافادو_كور_ستشيما_يملك_فورمات": "bravado_core.schema.has_format",
    "برافادو_كور_سواجير_20_فاليداتور_جلب_فاليداتور_نوع": "bravado_core.swagger20_validator.get_validator_type",
    "برافادو_كور_سواجير_20_فاليداتور_ديسكريميناتور_فاليداتور": "bravado_core.swagger20_validator.discriminator_validator",
    "برافادو_كور_سواجير_20_فاليداتور_ريف_فاليداتور": "bravado_core.swagger20_validator.ref_validator",
    "برافادو_كور_سواجير_20_فاليداتور_ريكويريد_فاليداتور": "bravado_core.swagger20_validator.required_validator",
    "برافادو_كور_سواجير_20_فاليداتور_فورمات_فاليداتور": "bravado_core.swagger20_validator.format_validator",
    "برافادو_كور_سواجير_20_فاليداتور_نوع_فاليداتور": "bravado_core.swagger20_validator.type_validator",
    "برافادو_كور_سواجير_20_فاليداتور_ينوم_فاليداتور": "bravado_core.swagger20_validator.enum_validator",
    "برافادو_كور_سيكوريتي_ديفينيتيون_سيكوريتي_ديفينيتيون": "bravado_core.security_definition.SecurityDefinition",
    "برافادو_كور_سيكوريتي_ريكويريمينت_سيكوريتي_ريكويريمينت": "bravado_core.security_requirement.SecurityRequirement",
    "برافادو_كور_فاليدات_سكروب_سينسيتيف_قيمة": "bravado_core.validate.scrub_sensitive_value",
    "برافادو_كور_فاليدات_فاليدات_اري": "bravado_core.validate.validate_array",
    "برافادو_كور_فاليدات_فاليدات_بريميتيف": "bravado_core.validate.validate_primitive",
    "برافادو_كور_فاليدات_فاليدات_ستشيما_وبجيكت": "bravado_core.validate.validate_schema_object",
    "برافادو_كور_فاليدات_فاليدات_سيكوريتي_وبجيكت": "bravado_core.validate.validate_security_object",
    "برافادو_كور_فاليدات_فاليدات_وبجيكت": "bravado_core.validate.validate_object",
    "برافادو_كور_فورماتير_NO_OP": "bravado_core.formatter.NO_OP",
    "برافادو_كور_فورماتير_إلى_بيثون": "bravado_core.formatter.to_python",
    "برافادو_كور_فورماتير_إلى_وير": "bravado_core.formatter.to_wire",
    "برافادو_كور_فورماتير_ريتورن_صحيح_غلاف": "bravado_core.formatter.return_true_wrapper",
    "برافادو_كور_فورماتير_سواجير_فورمات": "bravado_core.formatter.SwaggerFormat",
    "برافادو_كور_مارشال_مارشال_اري": "bravado_core.marshal.marshal_array",
    "برافادو_كور_مارشال_مارشال_بريميتيف": "bravado_core.marshal.marshal_primitive",
    "برافادو_كور_مارشال_مارشال_ستشيما_وبجيكت": "bravado_core.marshal.marshal_schema_object",
    "برافادو_كور_مارشال_مارشال_موديل": "bravado_core.marshal.marshal_model",
    "برافادو_كور_مارشال_مارشال_وبجيكت": "bravado_core.marshal.marshal_object",
    "برافادو_كور_موديل_إنشاء_موديل_دوكسترينج": "bravado_core.model.create_model_docstring",
    "برافادو_كور_موديل_إنشاء_موديل_نوع": "bravado_core.model.create_model_type",
    "برافادو_كور_موديل_موديل": "bravado_core.model.Model",
    "برافادو_كور_موديل_موديل_دوكسترينج": "bravado_core.model.ModelDocstring",
    "برافادو_كور_موديل_موديل_ديسكوفيري": "bravado_core.model.model_discovery",
    "برافادو_كور_موديل_موديل_مارشال": "bravado_core.model.Model.marshal",
    "برافادو_كور_موديل_موديل_ميتا": "bravado_core.model.ModelMeta",
    "برافادو_كور_موديل_موديل_ونمارشال": "bravado_core.model.Model.unmarshal",
    "برافادو_كور_موديل_موديل_يسينستانك": "bravado_core.model.Model.isinstance",
    "برافادو_كور_موديل_هل_موديل": "bravado_core.model.is_model",
    "برافادو_كور_موديل_هل_وبجيكت": "bravado_core.model.is_object",
    "برافادو_كور_وبيراتيون_بويلد_بارامس": "bravado_core.operation.build_params",
    "برافادو_كور_وبيراتيون_وبيراتيون": "bravado_core.operation.Operation",
    "برافادو_كور_وبيراتيون_وبيراتيون_برودوسيس": "bravado_core.operation.Operation.produces",
    "برافادو_كور_وبيراتيون_وبيراتيون_سيكوريتي_باراميتيرس": "bravado_core.operation.Operation.security_parameters",
    "برافادو_كور_وبيراتيون_وبيراتيون_سيكوريتي_ريكويريمينتس": "bravado_core.operation.Operation.security_requirements",
    "برافادو_كور_وبيراتيون_وبيراتيون_سيكوريتي_سبيكس": "bravado_core.operation.Operation.security_specs",
    "برافادو_كور_وبيراتيون_وبيراتيون_فروم_سبيك": "bravado_core.operation.Operation.from_spec",
    "برافادو_كور_وبيراتيون_وبيراتيون_كونسوميس": "bravado_core.operation.Operation.consumes",
    "برافادو_كور_وبيراتيون_وبيراتيون_هل_يكوال": "bravado_core.operation.Operation.is_equal",
    "برافادو_كور_وبيراتيون_وبيراتيون_وبيراتيون_يد": "bravado_core.operation.Operation.operation_id",
    "برافادو_كور_وتيل_الياس_مفتاح_قاموس": "bravado_core.util.AliasKeyDict",
    "برافادو_كور_وتيل_الياس_مفتاح_قاموس_أضف_الياس": "bravado_core.util.AliasKeyDict.add_alias",
    "برافادو_كور_وتيل_الياس_مفتاح_قاموس_اسحب": "bravado_core.util.AliasKeyDict.pop",
    "برافادو_كور_وتيل_الياس_مفتاح_قاموس_انسخ": "bravado_core.util.AliasKeyDict.copy",
    "برافادو_كور_وتيل_الياس_مفتاح_قاموس_جلب": "bravado_core.util.AliasKeyDict.get",
    "برافادو_كور_وتيل_الياس_مفتاح_قاموس_ديتيرمين_مفتاح": "bravado_core.util.AliasKeyDict.determine_key",
    "برافادو_كور_وتيل_ديتيرمين_وبجيكت_نوع": "bravado_core.util.determine_object_type",
    "برافادو_كور_وتيل_ريكورسيف_استدعاء_استثناء": "bravado_core.util.RecursiveCallException",
    "برافادو_كور_وتيل_سانيتيز_اسم": "bravado_core.util.sanitize_name",
    "برافادو_كور_وتيل_ستريب_كسكوب": "bravado_core.util.strip_xscope",
    "برافادو_كور_وتيل_كسول_كلاس_اتريبوت": "bravado_core.util.lazy_class_attribute",
    "برافادو_كور_وتيل_مخزّن_بروبيرتي": "bravado_core.util.cached_property",
    "برافادو_كور_وتيل_ميمويز_حسب_يد": "bravado_core.util.memoize_by_id",
    "برافادو_كور_وتيل_وبجيكت_نوع": "bravado_core.util.ObjectType",
    "برافادو_كور_وتيل_وبجيكت_نوع_جلب_روت_هولدير": "bravado_core.util.ObjectType.get_root_holder",
    "برافادو_كور_ونمارشال_ونمارشال_اري": "bravado_core.unmarshal.unmarshal_array",
    "برافادو_كور_ونمارشال_ونمارشال_بريميتيف": "bravado_core.unmarshal.unmarshal_primitive",
    "برافادو_كور_ونمارشال_ونمارشال_ستشيما_وبجيكت": "bravado_core.unmarshal.unmarshal_schema_object",
    "برافادو_كور_ونمارشال_ونمارشال_موديل": "bravado_core.unmarshal.unmarshal_model",
    "برافادو_كور_ونمارشال_ونمارشال_وبجيكت": "bravado_core.unmarshal.unmarshal_object",
}

BRAVADO_CORE_CONSTS = {
    "برافادو_كور_بارام_APP_JSON": "bravado_core.param.APP_JSON",
    "برافادو_كور_بارام_APP_مسجباك": "bravado_core.param.APP_MSGPACK",
    "برافادو_كور_ريساورك_PY2": "bravado_core.resource.PY2",
    "برافادو_كور_ريسبونس_APP_JSON": "bravado_core.response.APP_JSON",
    "برافادو_كور_ريسبونس_APP_مسجباك": "bravado_core.response.APP_MSGPACK",
    "برافادو_كور_سبيك_فلاتينينج_MODEL_ماركير": "bravado_core.spec_flattening.MODEL_MARKER",
    "برافادو_كور_سواجير_20_فاليداتور_MODEL_ماركير": "bravado_core.swagger20_validator.MODEL_MARKER",
    "برافادو_كور_كونتينت_نوع_APP_JSON": "bravado_core.content_type.APP_JSON",
    "برافادو_كور_كونتينت_نوع_APP_مسجباك": "bravado_core.content_type.APP_MSGPACK",
    "برافادو_كور_مارشال_MODEL_ماركير": "bravado_core.marshal.MODEL_MARKER",
    "برافادو_كور_موديل_MODEL_ماركير": "bravado_core.model.MODEL_MARKER",
    "برافادو_كور_وبيراتيون_PY2": "bravado_core.operation.PY2",
    "برافادو_كور_ونمارشال_MODEL_ماركير": "bravado_core.unmarshal.MODEL_MARKER",
}

IMPORT_MODULES = ['bravado_core', 'bravado_core.content_type', 'bravado_core.docstring', 'bravado_core.exception', 'bravado_core.formatter', 'bravado_core.marshal', 'bravado_core.model', 'bravado_core.operation', 'bravado_core.param', 'bravado_core.request', 'bravado_core.resource', 'bravado_core.response', 'bravado_core.schema', 'bravado_core.security_definition', 'bravado_core.security_requirement', 'bravado_core.spec', 'bravado_core.spec_flattening', 'bravado_core.swagger20_validator', 'bravado_core.unmarshal', 'bravado_core.util', 'bravado_core.validate']
IMPORT_CHECK = r"(?<![\w.])(?:bravado_core)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BRAVADO_CORE_HELP = [
    "# bravado_core - مكتبة bravado_core للغة APL",
]

_BRAVADO_CORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bravado_core_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BRAVADO_CORE_CONSTS:
        return BRAVADO_CORE_CONSTS[word]
    if word in BRAVADO_CORE_FUNCS:
        return BRAVADO_CORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BRAVADO_CORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BRAVADO_CORE_TOKEN.sub(_bravado_core_replace, text)
