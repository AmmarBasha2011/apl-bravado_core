# مكتبة bravado_core للغة APL

مكتبة bravado_core للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `bravado_core`.

## التثبيت

```
عمار مكتبة تحميل bravado_core
```

أو من داخل مشروعك:

```apl
استورد bravado_core
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `bravado_core`، فلازم تكون متسطبة:

```
pip install bravado-core
```

## الكلمات اللي بتضيفها

**153 عنصراً عربياً** (الدوال: 140، الثوابت: 13).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `برافادو_كور_استثناء_سواجير_خطأ` | `bravado_core.exception.SwaggerError` | دالة |
| `برافادو_كور_استثناء_سواجير_ستشيما_خطأ` | `bravado_core.exception.SwaggerSchemaError` | دالة |
| `برافادو_كور_استثناء_سواجير_سيكوريتي_فاليداتيون_خطأ` | `bravado_core.exception.SwaggerSecurityValidationError` | دالة |
| `برافادو_كور_استثناء_سواجير_فاليداتيون_خطأ` | `bravado_core.exception.SwaggerValidationError` | دالة |
| `برافادو_كور_استثناء_سواجير_مابينج_خطأ` | `bravado_core.exception.SwaggerMappingError` | دالة |
| `برافادو_كور_استثناء_ماتشينج_ريسبونس_نوت_فاوند` | `bravado_core.exception.MatchingResponseNotFound` | دالة |
| `برافادو_كور_استثناء_وراب_استثناء` | `bravado_core.exception.wrap_exception` | دالة |
| `برافادو_كور_بارام_أضف_ملف` | `bravado_core.param.add_file` | دالة |
| `برافادو_كور_بارام_بارام` | `bravado_core.param.Param` | دالة |
| `برافادو_كور_بارام_بارام_يملك_افتراضي` | `bravado_core.param.Param.has_default` | دالة |
| `برافادو_كور_بارام_جلب_بارام_نوع_سبيك` | `bravado_core.param.get_param_type_spec` | دالة |
| `برافادو_كور_بارام_سترينجيفي_بودي` | `bravado_core.param.stringify_body` | دالة |
| `برافادو_كور_بارام_كاست_ريكويست_بارام` | `bravado_core.param.cast_request_param` | دالة |
| `برافادو_كور_بارام_مارشال_بارام` | `bravado_core.param.marshal_param` | دالة |
| `برافادو_كور_بارام_مارشال_كوليكتيون_فورمات` | `bravado_core.param.marshal_collection_format` | دالة |
| `برافادو_كور_بارام_نص_إلى_بولين` | `bravado_core.param.string_to_boolean` | دالة |
| `برافادو_كور_بارام_ونمارشال_بارام` | `bravado_core.param.unmarshal_param` | دالة |
| `برافادو_كور_بارام_ونمارشال_كوليكتيون_فورمات` | `bravado_core.param.unmarshal_collection_format` | دالة |
| `برافادو_كور_بارام_ينكود_ريكويست_بارام` | `bravado_core.param.encode_request_param` | دالة |
| `برافادو_كور_دوكسترينج_إنشاء_بارام_دوكسترينج` | `bravado_core.docstring.create_param_docstring` | دالة |
| `برافادو_كور_دوكسترينج_إنشاء_وبيراتيون_دوكسترينج` | `bravado_core.docstring.create_operation_docstring` | دالة |
| `برافادو_كور_دوكسترينج_فورماتيد_نوع` | `bravado_core.docstring.formatted_type` | دالة |
| `برافادو_كور_دوكسترينج_وبيراتيون_دوكسترينج_غلاف` | `bravado_core.docstring.operation_docstring_wrapper` | دالة |
| `برافادو_كور_ريساورك_بويلد_ريساورسيس` | `bravado_core.resource.build_resources` | دالة |
| `برافادو_كور_ريساورك_ريساورك` | `bravado_core.resource.Resource` | دالة |
| `برافادو_كور_ريساورك_ريساورك_هل_يكوال` | `bravado_core.resource.Resource.is_equal` | دالة |
| `برافادو_كور_ريساورك_كونفيرت_مسار_إلى_ريساورك` | `bravado_core.resource.convert_path_to_resource` | دالة |
| `برافادو_كور_ريسبونس_اوتجوينج_ريسبونس` | `bravado_core.response.OutgoingResponse` | دالة |
| `برافادو_كور_ريسبونس_اوتجوينج_ريسبونس_جسون` | `bravado_core.response.OutgoingResponse.json` | دالة |
| `برافادو_كور_ريسبونس_جلب_ريسبونس_سبيك` | `bravado_core.response.get_response_spec` | دالة |
| `برافادو_كور_ريسبونس_فاليدات_ريسبونس` | `bravado_core.response.validate_response` | دالة |
| `برافادو_كور_ريسبونس_فاليدات_ريسبونس_بودي` | `bravado_core.response.validate_response_body` | دالة |
| `برافادو_كور_ريسبونس_فاليدات_ريسبونس_هيديرس` | `bravado_core.response.validate_response_headers` | دالة |
| `برافادو_كور_ريسبونس_ونمارشال_ريسبونس` | `bravado_core.response.unmarshal_response` | دالة |
| `برافادو_كور_ريسبونس_ينكومينج_ريسبونس` | `bravado_core.response.IncomingResponse` | دالة |
| `برافادو_كور_ريسبونس_ينكومينج_ريسبونس_جسون` | `bravado_core.response.IncomingResponse.json` | دالة |
| `برافادو_كور_ريكويست_ونمارشال_ريكويست` | `bravado_core.request.unmarshal_request` | دالة |
| `برافادو_كور_ريكويست_ينكومينج_ريكويست` | `bravado_core.request.IncomingRequest` | دالة |
| `برافادو_كور_ريكويست_ينكومينج_ريكويست_جسون` | `bravado_core.request.IncomingRequest.json` | دالة |
| `برافادو_كور_سبيك_باسيك_HTTP_فوتور` | `bravado_core.spec.BasicHTTPFuture` | دالة |
| `برافادو_كور_سبيك_باسيك_HTTP_فوتور_نتيجة` | `bravado_core.spec.BasicHTTPFuture.result` | دالة |
| `برافادو_كور_سبيك_باسيك_HTTP_كلينت` | `bravado_core.spec.BasicHTTPClient` | دالة |
| `برافادو_كور_سبيك_باسيك_HTTP_كلينت_ريكويست` | `bravado_core.spec.BasicHTTPClient.request` | دالة |
| `برافادو_كور_سبيك_بويلد_ابي_سيرفينج_ورل` | `bravado_core.spec.build_api_serving_url` | دالة |
| `برافادو_كور_سبيك_بويلد_هتب_هاندليرس` | `bravado_core.spec.build_http_handlers` | دالة |
| `برافادو_كور_سبيك_سبيك` | `bravado_core.spec.Spec` | دالة |
| `برافادو_كور_سبيك_سبيك_بويلد` | `bravado_core.spec.Spec.build` | دالة |
| `برافادو_كور_سبيك_سبيك_جلب_ريف_هاندليرس` | `bravado_core.spec.Spec.get_ref_handlers` | دالة |
| `برافادو_كور_سبيك_سبيك_جلب_فورمات` | `bravado_core.spec.Spec.get_format` | دالة |
| `برافادو_كور_سبيك_سبيك_جلب_وب_فور_ريكويست` | `bravado_core.spec.Spec.get_op_for_request` | دالة |
| `برافادو_كور_سبيك_سبيك_ديريف` | `bravado_core.spec.Spec.deref` | دالة |
| `برافادو_كور_سبيك_سبيك_ريجيستير_فورمات` | `bravado_core.spec.Spec.register_format` | دالة |
| `برافادو_كور_سبيك_سبيك_ريسولفير` | `bravado_core.spec.Spec.resolver` | دالة |
| `برافادو_كور_سبيك_سبيك_فروم_قاموس` | `bravado_core.spec.Spec.from_dict` | دالة |
| `برافادو_كور_سبيك_سبيك_فلاتينيد_سبيك` | `bravado_core.spec.Spec.flattened_spec` | دالة |
| `برافادو_كور_سبيك_سبيك_كلينت_سبيك_قاموس` | `bravado_core.spec.Spec.client_spec_dict` | دالة |
| `برافادو_كور_سبيك_سبيك_هل_يكوال` | `bravado_core.spec.Spec.is_equal` | دالة |
| `برافادو_كور_سبيك_فلاتينينج_فلاتينيد_سبيك` | `bravado_core.spec_flattening.flattened_spec` | دالة |
| `برافادو_كور_سبيك_هل_يامل` | `bravado_core.spec.is_yaml` | دالة |
| `برافادو_كور_ستشيما_جلب_افتراضي` | `bravado_core.schema.get_default` | دالة |
| `برافادو_كور_ستشيما_جلب_سبيك_فور_بروب` | `bravado_core.schema.get_spec_for_prop` | دالة |
| `برافادو_كور_ستشيما_جلب_فورمات` | `bravado_core.schema.get_format` | دالة |
| `برافادو_كور_ستشيما_جلب_نوع_فروم_ستشيما` | `bravado_core.schema.get_type_from_schema` | دالة |
| `برافادو_كور_ستشيما_كولابسيد_بروبيرتيس` | `bravado_core.schema.collapsed_properties` | دالة |
| `برافادو_كور_ستشيما_كولابسيد_ريكويريد` | `bravado_core.schema.collapsed_required` | دالة |
| `برافادو_كور_ستشيما_هاندل_نول_قيمة` | `bravado_core.schema.handle_null_value` | دالة |
| `برافادو_كور_ستشيما_هل_بارام_سبيك` | `bravado_core.schema.is_param_spec` | دالة |
| `برافادو_كور_ستشيما_هل_بروب_نولابل` | `bravado_core.schema.is_prop_nullable` | دالة |
| `برافادو_كور_ستشيما_هل_ريف` | `bravado_core.schema.is_ref` | دالة |
| `برافادو_كور_ستشيما_هل_ريكويريد` | `bravado_core.schema.is_required` | دالة |
| `برافادو_كور_ستشيما_هل_قائمة_ليك` | `bravado_core.schema.is_list_like` | دالة |
| `برافادو_كور_ستشيما_هل_قاموس_ليك` | `bravado_core.schema.is_dict_like` | دالة |
| `برافادو_كور_ستشيما_يملك_افتراضي` | `bravado_core.schema.has_default` | دالة |
| `برافادو_كور_ستشيما_يملك_فورمات` | `bravado_core.schema.has_format` | دالة |
| `برافادو_كور_سواجير_20_فاليداتور_جلب_فاليداتور_نوع` | `bravado_core.swagger20_validator.get_validator_type` | دالة |
| `برافادو_كور_سواجير_20_فاليداتور_ديسكريميناتور_فاليداتور` | `bravado_core.swagger20_validator.discriminator_validator` | دالة |
| `برافادو_كور_سواجير_20_فاليداتور_ريف_فاليداتور` | `bravado_core.swagger20_validator.ref_validator` | دالة |
| `برافادو_كور_سواجير_20_فاليداتور_ريكويريد_فاليداتور` | `bravado_core.swagger20_validator.required_validator` | دالة |
| `برافادو_كور_سواجير_20_فاليداتور_فورمات_فاليداتور` | `bravado_core.swagger20_validator.format_validator` | دالة |
| `برافادو_كور_سواجير_20_فاليداتور_نوع_فاليداتور` | `bravado_core.swagger20_validator.type_validator` | دالة |
| `برافادو_كور_سواجير_20_فاليداتور_ينوم_فاليداتور` | `bravado_core.swagger20_validator.enum_validator` | دالة |
| `برافادو_كور_سيكوريتي_ديفينيتيون_سيكوريتي_ديفينيتيون` | `bravado_core.security_definition.SecurityDefinition` | دالة |
| `برافادو_كور_سيكوريتي_ريكويريمينت_سيكوريتي_ريكويريمينت` | `bravado_core.security_requirement.SecurityRequirement` | دالة |
| `برافادو_كور_فاليدات_سكروب_سينسيتيف_قيمة` | `bravado_core.validate.scrub_sensitive_value` | دالة |
| `برافادو_كور_فاليدات_فاليدات_اري` | `bravado_core.validate.validate_array` | دالة |
| `برافادو_كور_فاليدات_فاليدات_بريميتيف` | `bravado_core.validate.validate_primitive` | دالة |
| `برافادو_كور_فاليدات_فاليدات_ستشيما_وبجيكت` | `bravado_core.validate.validate_schema_object` | دالة |
| `برافادو_كور_فاليدات_فاليدات_سيكوريتي_وبجيكت` | `bravado_core.validate.validate_security_object` | دالة |
| `برافادو_كور_فاليدات_فاليدات_وبجيكت` | `bravado_core.validate.validate_object` | دالة |
| `برافادو_كور_فورماتير_NO_OP` | `bravado_core.formatter.NO_OP` | دالة |
| `برافادو_كور_فورماتير_إلى_بيثون` | `bravado_core.formatter.to_python` | دالة |
| `برافادو_كور_فورماتير_إلى_وير` | `bravado_core.formatter.to_wire` | دالة |
| `برافادو_كور_فورماتير_ريتورن_صحيح_غلاف` | `bravado_core.formatter.return_true_wrapper` | دالة |
| `برافادو_كور_فورماتير_سواجير_فورمات` | `bravado_core.formatter.SwaggerFormat` | دالة |
| `برافادو_كور_مارشال_مارشال_اري` | `bravado_core.marshal.marshal_array` | دالة |
| `برافادو_كور_مارشال_مارشال_بريميتيف` | `bravado_core.marshal.marshal_primitive` | دالة |
| `برافادو_كور_مارشال_مارشال_ستشيما_وبجيكت` | `bravado_core.marshal.marshal_schema_object` | دالة |
| `برافادو_كور_مارشال_مارشال_موديل` | `bravado_core.marshal.marshal_model` | دالة |
| `برافادو_كور_مارشال_مارشال_وبجيكت` | `bravado_core.marshal.marshal_object` | دالة |
| `برافادو_كور_موديل_إنشاء_موديل_دوكسترينج` | `bravado_core.model.create_model_docstring` | دالة |
| `برافادو_كور_موديل_إنشاء_موديل_نوع` | `bravado_core.model.create_model_type` | دالة |
| `برافادو_كور_موديل_موديل` | `bravado_core.model.Model` | دالة |
| `برافادو_كور_موديل_موديل_دوكسترينج` | `bravado_core.model.ModelDocstring` | دالة |
| `برافادو_كور_موديل_موديل_ديسكوفيري` | `bravado_core.model.model_discovery` | دالة |
| `برافادو_كور_موديل_موديل_مارشال` | `bravado_core.model.Model.marshal` | دالة |
| `برافادو_كور_موديل_موديل_ميتا` | `bravado_core.model.ModelMeta` | دالة |
| `برافادو_كور_موديل_موديل_ونمارشال` | `bravado_core.model.Model.unmarshal` | دالة |
| `برافادو_كور_موديل_موديل_يسينستانك` | `bravado_core.model.Model.isinstance` | دالة |
| `برافادو_كور_موديل_هل_موديل` | `bravado_core.model.is_model` | دالة |
| `برافادو_كور_موديل_هل_وبجيكت` | `bravado_core.model.is_object` | دالة |
| `برافادو_كور_وبيراتيون_بويلد_بارامس` | `bravado_core.operation.build_params` | دالة |
| `برافادو_كور_وبيراتيون_وبيراتيون` | `bravado_core.operation.Operation` | دالة |
| `برافادو_كور_وبيراتيون_وبيراتيون_برودوسيس` | `bravado_core.operation.Operation.produces` | دالة |
| `برافادو_كور_وبيراتيون_وبيراتيون_سيكوريتي_باراميتيرس` | `bravado_core.operation.Operation.security_parameters` | دالة |
| `برافادو_كور_وبيراتيون_وبيراتيون_سيكوريتي_ريكويريمينتس` | `bravado_core.operation.Operation.security_requirements` | دالة |
| `برافادو_كور_وبيراتيون_وبيراتيون_سيكوريتي_سبيكس` | `bravado_core.operation.Operation.security_specs` | دالة |
| `برافادو_كور_وبيراتيون_وبيراتيون_فروم_سبيك` | `bravado_core.operation.Operation.from_spec` | دالة |
| `برافادو_كور_وبيراتيون_وبيراتيون_كونسوميس` | `bravado_core.operation.Operation.consumes` | دالة |
| `برافادو_كور_وبيراتيون_وبيراتيون_هل_يكوال` | `bravado_core.operation.Operation.is_equal` | دالة |
| `برافادو_كور_وبيراتيون_وبيراتيون_وبيراتيون_يد` | `bravado_core.operation.Operation.operation_id` | دالة |
| `برافادو_كور_وتيل_الياس_مفتاح_قاموس` | `bravado_core.util.AliasKeyDict` | دالة |
| `برافادو_كور_وتيل_الياس_مفتاح_قاموس_أضف_الياس` | `bravado_core.util.AliasKeyDict.add_alias` | دالة |
| `برافادو_كور_وتيل_الياس_مفتاح_قاموس_اسحب` | `bravado_core.util.AliasKeyDict.pop` | دالة |
| `برافادو_كور_وتيل_الياس_مفتاح_قاموس_انسخ` | `bravado_core.util.AliasKeyDict.copy` | دالة |
| `برافادو_كور_وتيل_الياس_مفتاح_قاموس_جلب` | `bravado_core.util.AliasKeyDict.get` | دالة |
| `برافادو_كور_وتيل_الياس_مفتاح_قاموس_ديتيرمين_مفتاح` | `bravado_core.util.AliasKeyDict.determine_key` | دالة |
| `برافادو_كور_وتيل_ديتيرمين_وبجيكت_نوع` | `bravado_core.util.determine_object_type` | دالة |
| `برافادو_كور_وتيل_ريكورسيف_استدعاء_استثناء` | `bravado_core.util.RecursiveCallException` | دالة |
| `برافادو_كور_وتيل_سانيتيز_اسم` | `bravado_core.util.sanitize_name` | دالة |
| `برافادو_كور_وتيل_ستريب_كسكوب` | `bravado_core.util.strip_xscope` | دالة |
| `برافادو_كور_وتيل_كسول_كلاس_اتريبوت` | `bravado_core.util.lazy_class_attribute` | دالة |
| `برافادو_كور_وتيل_مخزّن_بروبيرتي` | `bravado_core.util.cached_property` | دالة |
| `برافادو_كور_وتيل_ميمويز_حسب_يد` | `bravado_core.util.memoize_by_id` | دالة |
| `برافادو_كور_وتيل_وبجيكت_نوع` | `bravado_core.util.ObjectType` | دالة |
| `برافادو_كور_وتيل_وبجيكت_نوع_جلب_روت_هولدير` | `bravado_core.util.ObjectType.get_root_holder` | دالة |
| `برافادو_كور_ونمارشال_ونمارشال_اري` | `bravado_core.unmarshal.unmarshal_array` | دالة |
| `برافادو_كور_ونمارشال_ونمارشال_بريميتيف` | `bravado_core.unmarshal.unmarshal_primitive` | دالة |
| `برافادو_كور_ونمارشال_ونمارشال_ستشيما_وبجيكت` | `bravado_core.unmarshal.unmarshal_schema_object` | دالة |
| `برافادو_كور_ونمارشال_ونمارشال_موديل` | `bravado_core.unmarshal.unmarshal_model` | دالة |
| `برافادو_كور_ونمارشال_ونمارشال_وبجيكت` | `bravado_core.unmarshal.unmarshal_object` | دالة |
| `برافادو_كور_بارام_APP_JSON` | `bravado_core.param.APP_JSON` | ثابت |
| `برافادو_كور_بارام_APP_مسجباك` | `bravado_core.param.APP_MSGPACK` | ثابت |
| `برافادو_كور_ريساورك_PY2` | `bravado_core.resource.PY2` | ثابت |
| `برافادو_كور_ريسبونس_APP_JSON` | `bravado_core.response.APP_JSON` | ثابت |
| `برافادو_كور_ريسبونس_APP_مسجباك` | `bravado_core.response.APP_MSGPACK` | ثابت |
| `برافادو_كور_سبيك_فلاتينينج_MODEL_ماركير` | `bravado_core.spec_flattening.MODEL_MARKER` | ثابت |
| `برافادو_كور_سواجير_20_فاليداتور_MODEL_ماركير` | `bravado_core.swagger20_validator.MODEL_MARKER` | ثابت |
| `برافادو_كور_كونتينت_نوع_APP_JSON` | `bravado_core.content_type.APP_JSON` | ثابت |
| `برافادو_كور_كونتينت_نوع_APP_مسجباك` | `bravado_core.content_type.APP_MSGPACK` | ثابت |
| `برافادو_كور_مارشال_MODEL_ماركير` | `bravado_core.marshal.MODEL_MARKER` | ثابت |
| `برافادو_كور_موديل_MODEL_ماركير` | `bravado_core.model.MODEL_MARKER` | ثابت |
| `برافادو_كور_وبيراتيون_PY2` | `bravado_core.operation.PY2` | ثابت |
| `برافادو_كور_ونمارشال_MODEL_ماركير` | `bravado_core.unmarshal.MODEL_MARKER` | ثابت |
