"""مولّد تلقائياً — مكتبة smsapi_client لـ APL.

مكتبة smsapi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية smsapi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SMSAPI_CLIENT_FUNCS = {
    "سمسابي_ابي_ابي": "smsapi.api.Api",
    "سمسابي_استثناء_سمس_ابي_استثناء": "smsapi.exception.SmsApiException",
    "سمسابي_استثناء_سمس_ابي_استثناء_فروم_قاموس": "smsapi.exception.SmsApiException.from_dict",
    "سمسابي_استثناء_سيند_استثناء": "smsapi.exception.SendException",
    "سمسابي_استثناء_سيند_استثناء_أضف_ينفاليد_رقم": "smsapi.exception.SendException.add_invalid_number",
    "سمسابي_استثناء_سيند_استثناء_فروم_قاموس": "smsapi.exception.SendException.from_dict",
    "سمسابي_استثناء_كلينت_استثناء": "smsapi.exception.ClientException",
    "سمسابي_استثناء_يندبوينت_استثناء": "smsapi.exception.EndpointException",
    "سمسابي_اكاونت_ابي_اكاونت": "smsapi.account.api.Account",
    "سمسابي_اكاونت_ابي_اكاونت_إنشاء_وسير": "smsapi.account.api.Account.create_user",
    "سمسابي_اكاونت_ابي_اكاونت_بالانك": "smsapi.account.api.Account.balance",
    "سمسابي_اكاونت_ابي_اكاونت_حدّث_وسير": "smsapi.account.api.Account.update_user",
    "سمسابي_اكاونت_ابي_اكاونت_قائمة_وسيرس": "smsapi.account.api.Account.list_users",
    "سمسابي_اكاونت_ابي_اكاونت_وسير": "smsapi.account.api.Account.user",
    "سمسابي_اكاونت_ابي_باراميتيرس_ترانسفورمير": "smsapi.account.api.parameters_transformer",
    "سمسابي_اكاونت_موديلس_اكاونت_بالانك_نتيجة": "smsapi.account.models.AccountBalanceResult",
    "سمسابي_اكاونت_موديلس_اكاونت_بالانك_نتيجة_فروم_قاموس": "smsapi.account.models.AccountBalanceResult.from_dict",
    "سمسابي_اكاونت_موديلس_وسير_نتيجة": "smsapi.account.models.UserResult",
    "سمسابي_اوث_بيرير_اوث": "smsapi.auth.BearerAuth",
    "سمسابي_بلاكليست_ابي_بلاكليست": "smsapi.blacklist.api.Blacklist",
    "سمسابي_بلاكليست_ابي_بلاكليست_أضف_فون_رقم": "smsapi.blacklist.api.Blacklist.add_phone_number",
    "سمسابي_بلاكليست_ابي_بلاكليست_احذف_فون_رقم": "smsapi.blacklist.api.Blacklist.delete_phone_number",
    "سمسابي_بلاكليست_ابي_بلاكليست_احذف_كل_فون_أرقام": "smsapi.blacklist.api.Blacklist.delete_all_phone_numbers",
    "سمسابي_بلاكليست_ابي_بلاكليست_قائمة_فون_أرقام": "smsapi.blacklist.api.Blacklist.list_phone_numbers",
    "سمسابي_بلاكليست_موديلس_بلاكليست_فون_رقم": "smsapi.blacklist.models.BlacklistPhoneNumber",
    "سمسابي_سمس_ابي_احذف_سمس_بارامس_ترانسفورمير": "smsapi.sms.api.delete_sms_params_transformer",
    "سمسابي_سمس_ابي_باراميتيرس_ترانسفورمير": "smsapi.sms.api.parameters_transformer",
    "سمسابي_سمس_ابي_سمس": "smsapi.sms.api.Sms",
    "سمسابي_سمس_ابي_سمس_احذف_ستشيدوليد": "smsapi.sms.api.Sms.remove_scheduled",
    "سمسابي_سمس_ابي_سمس_سيند": "smsapi.sms.api.Sms.send",
    "سمسابي_سمس_ابي_سمس_سيند_إلى_جمّع": "smsapi.sms.api.Sms.send_to_group",
    "سمسابي_سمس_ابي_سمس_سيند_فاست": "smsapi.sms.api.Sms.send_fast",
    "سمسابي_سمس_ابي_سمس_سيند_فلاش": "smsapi.sms.api.Sms.send_flash",
    "سمسابي_سمس_موديل_سمس_سيند_نتيجة": "smsapi.sms.model.SmsSendResult",
    "سمسابي_سمس_موديل_سمس_سيند_نتيجة_بارس": "smsapi.sms.model.SmsSendResult.parse",
    "سمسابي_سيندير_ابي_باراميتيرس_ترانسفورمير": "smsapi.sender.api.parameters_transformer",
    "سمسابي_سيندير_ابي_سيندير": "smsapi.sender.api.Sender",
    "سمسابي_سيندير_ابي_سيندير_أضف": "smsapi.sender.api.Sender.add",
    "سمسابي_سيندير_ابي_سيندير_احذف": "smsapi.sender.api.Sender.remove",
    "سمسابي_سيندير_ابي_سيندير_افتراضي": "smsapi.sender.api.Sender.default",
    "سمسابي_سيندير_ابي_سيندير_تشيك": "smsapi.sender.api.Sender.check",
    "سمسابي_سيندير_ابي_سيندير_قائمة": "smsapi.sender.api.Sender.list",
    "سمسابي_سيندير_موديلس_سيندير_اسم_سوكسيس_نتيجة": "smsapi.sender.models.SenderNameSuccessResult",
    "سمسابي_سيندير_موديلس_سيندير_اسم_نتيجة": "smsapi.sender.models.SenderNameResult",
    "سمسابي_شورت_ورل_ابي_باراميتيرس_ترانسفورمير": "smsapi.short_url.api.parameters_transformer",
    "سمسابي_شورت_ورل_ابي_شورت_ورل": "smsapi.short_url.api.ShortUrl",
    "سمسابي_شورت_ورل_ابي_شورت_ورل_إنشاء_شورت_ورل": "smsapi.short_url.api.ShortUrl.create_short_url",
    "سمسابي_شورت_ورل_ابي_شورت_ورل_احذف_شورت_ورل": "smsapi.short_url.api.ShortUrl.remove_short_url",
    "سمسابي_شورت_ورل_ابي_شورت_ورل_جلب_شورت_ورل": "smsapi.short_url.api.ShortUrl.get_short_url",
    "سمسابي_شورت_ورل_ابي_شورت_ورل_جلب_كليكس": "smsapi.short_url.api.ShortUrl.get_clicks",
    "سمسابي_شورت_ورل_ابي_شورت_ورل_جلب_كليكس_حسب_موبيل_ديفيك": "smsapi.short_url.api.ShortUrl.get_clicks_by_mobile_device",
    "سمسابي_شورت_ورل_ابي_شورت_ورل_حدّث_شورت_ورل": "smsapi.short_url.api.ShortUrl.update_short_url",
    "سمسابي_شورت_ورل_ابي_شورت_ورل_قائمة_شورت_ورلس": "smsapi.short_url.api.ShortUrl.list_short_urls",
    "سمسابي_شورت_ورل_ابي_كليكس_باراميتيرس_ترانسفورمير": "smsapi.short_url.api.clicks_parameters_transformer",
    "سمسابي_شورت_ورل_موديلس_شورت_ورل": "smsapi.short_url.models.ShortUrl",
    "سمسابي_شورت_ورل_موديلس_شورت_ورل_كليك": "smsapi.short_url.models.ShortUrlClick",
    "سمسابي_شورت_ورل_موديلس_شورت_ورل_كليك_حسب_موبيل_ديفيك": "smsapi.short_url.models.ShortUrlClickByMobileDevice",
    "سمسابي_شورت_ورل_موديلس_شورت_ورل_كليك_حسب_موبيل_ديفيك_فروم_قاموس": "smsapi.short_url.models.ShortUrlClickByMobileDevice.from_dict",
    "سمسابي_شورت_ورل_موديلس_شورت_ورل_كليك_فروم_قاموس": "smsapi.short_url.models.ShortUrlClick.from_dict",
    "سمسابي_شورت_ورل_موديلس_شورت_ورل_كليك_ميساج": "smsapi.short_url.models.ShortUrlClickMessage",
    "سمسابي_فمس_ابي_احذف_سمس_بارامس_ترانسفورمير": "smsapi.vms.api.delete_sms_params_transformer",
    "سمسابي_فمس_ابي_باراميتيرس_ترانسفورمير": "smsapi.vms.api.parameters_transformer",
    "سمسابي_فمس_ابي_فمس": "smsapi.vms.api.Vms",
    "سمسابي_فمس_ابي_فمس_احذف_ستشيدوليد": "smsapi.vms.api.Vms.remove_scheduled",
    "سمسابي_فمس_ابي_فمس_سيند": "smsapi.vms.api.Vms.send",
    "سمسابي_فمس_ابي_فمس_سيند_إلى_جمّع": "smsapi.vms.api.Vms.send_to_group",
    "سمسابي_كلينت_سمس_ابي_بج_كلينت": "smsapi.client.SmsApiBgClient",
    "سمسابي_كلينت_سمس_ابي_بل_كلينت": "smsapi.client.SmsApiPlClient",
    "سمسابي_كلينت_سمس_ابي_سويدين_كلينت": "smsapi.client.SmsApiSwedenClient",
    "سمسابي_كلينت_سمس_ابي_كوم_كلينت": "smsapi.client.SmsApiComClient",
    "سمسابي_كلينت_كلينت": "smsapi.client.Client",
    "سمسابي_كونتاكتس_ابي_كونتاكتس": "smsapi.contacts.api.Contacts",
    "سمسابي_كونتاكتس_ابي_كونتاكتس_إنشاء_جمّع": "smsapi.contacts.api.Contacts.create_group",
    "سمسابي_كونتاكتس_ابي_كونتاكتس_إنشاء_جمّع_بيرميسيون": "smsapi.contacts.api.Contacts.create_group_permission",
    "سمسابي_كونتاكتس_ابي_كونتاكتس_إنشاء_كوستوم_فيلد": "smsapi.contacts.api.Contacts.create_custom_field",
    "سمسابي_كونتاكتس_ابي_كونتاكتس_إنشاء_كونتاكت": "smsapi.contacts.api.Contacts.create_contact",
    "سمسابي_كونتاكتس_ابي_كونتاكتس_احذف_جمّع": "smsapi.contacts.api.Contacts.delete_group",
    "سمسابي_كونتاكتس_ابي_كونتاكتس_احذف_كوستوم_فيلد": "smsapi.contacts.api.Contacts.delete_custom_field",
    "سمسابي_كونتاكتس_ابي_كونتاكتس_احذف_كونتاكت": "smsapi.contacts.api.Contacts.delete_contact",
    "سمسابي_كونتاكتس_ابي_كونتاكتس_احذف_وسير_جمّع_بيرميسيون": "smsapi.contacts.api.Contacts.delete_user_group_permission",
    "سمسابي_كونتاكتس_ابي_كونتاكتس_بين_كونتاكت_إلى_جمّع": "smsapi.contacts.api.Contacts.pin_contact_to_group",
    "سمسابي_كونتاكتس_ابي_كونتاكتس_جلب_جمّع": "smsapi.contacts.api.Contacts.get_group",
    "سمسابي_كونتاكتس_ابي_كونتاكتس_جلب_كونتاكت": "smsapi.contacts.api.Contacts.get_contact",
    "سمسابي_كونتاكتس_ابي_كونتاكتس_حدّث_جمّع": "smsapi.contacts.api.Contacts.update_group",
    "سمسابي_كونتاكتس_ابي_كونتاكتس_حدّث_كوستوم_فيلد": "smsapi.contacts.api.Contacts.update_custom_field",
    "سمسابي_كونتاكتس_ابي_كونتاكتس_حدّث_كونتاكت": "smsapi.contacts.api.Contacts.update_contact",
    "سمسابي_كونتاكتس_ابي_كونتاكتس_حدّث_وسير_جمّع_بيرميسيون": "smsapi.contacts.api.Contacts.update_user_group_permission",
    "سمسابي_كونتاكتس_ابي_كونتاكتس_ريستور_كونتاكتس_ين_تراش": "smsapi.contacts.api.Contacts.restore_contacts_in_trash",
    "سمسابي_كونتاكتس_ابي_كونتاكتس_عدد_كونتاكتس_ين_تراش": "smsapi.contacts.api.Contacts.count_contacts_in_trash",
    "سمسابي_كونتاكتس_ابي_كونتاكتس_قائمة_جراوبس": "smsapi.contacts.api.Contacts.list_groups",
    "سمسابي_كونتاكتس_ابي_كونتاكتس_قائمة_جمّع_بيرميسيونس": "smsapi.contacts.api.Contacts.list_group_permissions",
    "سمسابي_كونتاكتس_ابي_كونتاكتس_قائمة_كوستوم_فيلدس": "smsapi.contacts.api.Contacts.list_custom_fields",
    "سمسابي_كونتاكتس_ابي_كونتاكتس_قائمة_كونتاكت_جراوبس": "smsapi.contacts.api.Contacts.list_contact_groups",
    "سمسابي_كونتاكتس_ابي_كونتاكتس_قائمة_كونتاكتس": "smsapi.contacts.api.Contacts.list_contacts",
    "سمسابي_كونتاكتس_ابي_كونتاكتس_قائمة_وسير_جمّع_بيرميسيونس": "smsapi.contacts.api.Contacts.list_user_group_permissions",
    "سمسابي_كونتاكتس_ابي_كونتاكتس_كلين_تراش": "smsapi.contacts.api.Contacts.clean_trash",
    "سمسابي_كونتاكتس_ابي_كونتاكتس_كونتاكت_هل_ين_جمّع": "smsapi.contacts.api.Contacts.contact_is_in_group",
    "سمسابي_كونتاكتس_ابي_كونتاكتس_ونبين_كونتاكت_فروم_جمّع": "smsapi.contacts.api.Contacts.unpin_contact_from_group",
    "سمسابي_كونتاكتس_ابي_كونتاكتس_ونبين_كونتاكت_فروم_جمّع_حسب_كويري": "smsapi.contacts.api.Contacts.unpin_contact_from_group_by_query",
    "سمسابي_كونتاكتس_موديلس_جمّع_بيرميسيون_موديل": "smsapi.contacts.models.GroupPermissionModel",
    "سمسابي_كونتاكتس_موديلس_جمّع_موديل": "smsapi.contacts.models.GroupModel",
    "سمسابي_كونتاكتس_موديلس_جمّع_موديل_فروم_قاموس": "smsapi.contacts.models.GroupModel.from_dict",
    "سمسابي_كونتاكتس_موديلس_كوستوم_فيلد_موديل": "smsapi.contacts.models.CustomFieldModel",
    "سمسابي_كونتاكتس_موديلس_كونتاكت_موديل": "smsapi.contacts.models.ContactModel",
    "سمسابي_كونتاكتس_يكسيبتيونس_كونتاكتس_استثناء": "smsapi.contacts.exceptions.ContactsException",
    "سمسابي_كونتاكتس_يكسيبتيونس_كونتاكتس_استثناء_فروم_قاموس": "smsapi.contacts.exceptions.ContactsException.from_dict",
    "سمسابي_مس_ابي_احذف_سمس_بارامس_ترانسفورمير": "smsapi.mms.api.delete_sms_params_transformer",
    "سمسابي_مس_ابي_باراميتيرس_ترانسفورمير": "smsapi.mms.api.parameters_transformer",
    "سمسابي_مس_ابي_مس": "smsapi.mms.api.Mms",
    "سمسابي_مس_ابي_مس_احذف_ستشيدوليد": "smsapi.mms.api.Mms.remove_scheduled",
    "سمسابي_مس_ابي_مس_سيند": "smsapi.mms.api.Mms.send",
    "سمسابي_مس_ابي_مس_سيند_إلى_جمّع": "smsapi.mms.api.Mms.send_to_group",
    "سمسابي_مفا_ابي_باراميتيرس_ترانسفورمير": "smsapi.mfa.api.parameters_transformer",
    "سمسابي_مفا_ابي_مفا": "smsapi.mfa.api.Mfa",
    "سمسابي_مفا_ابي_مفا_سيند_مفا": "smsapi.mfa.api.Mfa.send_mfa",
    "سمسابي_مفا_ابي_مفا_فيريفي_مفا": "smsapi.mfa.api.Mfa.verify_mfa",
    "سمسابي_مفا_موديل_سمس_MFA_سيند_نتيجة": "smsapi.mfa.model.SmsMFASendResult",
    "سمسابي_مفا_موديل_سمس_MFA_سيند_نتيجة_بارس": "smsapi.mfa.model.SmsMFASendResult.parse",
    "سمسابي_مفا_موديل_سمس_MFA_فيريفي_نتيجة": "smsapi.mfa.model.SmsMFAVerifyResult",
    "سمسابي_مفا_موديل_سمس_MFA_فيريفي_نتيجة_بارس": "smsapi.mfa.model.SmsMFAVerifyResult.parse",
    "سمسابي_موديلس_احذف_ميساج_نتيجة": "smsapi.models.RemoveMessageResult",
    "سمسابي_موديلس_سيند_نتيجة": "smsapi.models.SendResult",
    "سمسابي_موديلس_موديل": "smsapi.models.Model",
    "سمسابي_موديلس_موديل_فروم_قاموس": "smsapi.models.Model.from_dict",
    "سمسابي_موديلس_موديل_كوليكتيون": "smsapi.models.ModelCollection",
    "سمسابي_موديلس_موديل_كوليكتيون_التالي": "smsapi.models.ModelCollection.next",
    "سمسابي_موديلس_موديل_كوليكتيون_بارس": "smsapi.models.ModelCollection.parse",
    "سمسابي_موديلس_نتيجة_كوليكتيون": "smsapi.models.ResultCollection",
    "سمسابي_موديلس_نتيجة_كوليكتيون_التالي": "smsapi.models.ResultCollection.next",
    "سمسابي_موديلس_نتيجة_كوليكتيون_بارس": "smsapi.models.ResultCollection.parse",
    "سمسابي_موديلس_هيدير_ديريكت_نتيجة": "smsapi.models.HeaderDirectResult",
    "سمسابي_موديلس_هيدير_ديريكت_نتيجة_فروم_قاموس": "smsapi.models.HeaderDirectResult.from_dict",
    "سمسابي_موديلس_ينفاليد_رقم": "smsapi.models.InvalidNumber",
    "سمسابي_موديلس_ينفاليد_رقم_فروم_قاموس": "smsapi.models.InvalidNumber.from_dict",
    "سمسابي_هلر_ابي_باراميتيرس_ترانسفورمير": "smsapi.hlr.api.parameters_transformer",
    "سمسابي_هلر_ابي_هلر": "smsapi.hlr.api.Hlr",
    "سمسابي_هلر_ابي_هلر_تشيك_رقم": "smsapi.hlr.api.Hlr.check_number",
    "سمسابي_هلر_ابي_هلر_نتيجة": "smsapi.hlr.api.HlrResult",
    "سمسابي_وتيلس_اربط_بارامس": "smsapi.utils.join_params",
    "سمسابي_وتيلس_ثابت_وفسيت": "smsapi.utils.FixedOffset",
    "سمسابي_وتيلس_ثابت_وفسيت_تزنام": "smsapi.utils.FixedOffset.tzname",
    "سمسابي_وتيلس_ثابت_وفسيت_دست": "smsapi.utils.FixedOffset.dst",
    "سمسابي_وتيلس_ثابت_وفسيت_وتكوفسيت": "smsapi.utils.FixedOffset.utcoffset",
    "سمسابي_وتيلس_حدّث_قاموس": "smsapi.utils.update_dict",
    "سمسابي_وتيلس_صفّي_قاموس": "smsapi.utils.filter_dict",
    "سمسابي_وتيلس_قاموس_ريبلاك": "smsapi.utils.dict_replace",
    "سمسابي_وتيلس_كونفيرت_إلى_وتف_8_نص": "smsapi.utils.convert_to_utf8_str",
    "سمسابي_وتيلس_كونفيرت_تاريخ_نص_إلى_تاريخ": "smsapi.utils.convert_date_str_to_date",
    "سمسابي_وتيلس_كونفيرت_يسو_8601_نص_إلى_تاريخ_ووقت": "smsapi.utils.convert_iso8601_str_to_datetime",
    "سمسابي_وتيلس_هل_هتب_سوكسيس": "smsapi.utils.is_http_success",
    "سمسابي_يندبوينت_بيند_ابي_يندبوينت": "smsapi.endpoint.bind_api_endpoint",
}

SMSAPI_CLIENT_CONSTS = {
}

IMPORT_MODULES = ['smsapi', 'smsapi.account.api', 'smsapi.account.models', 'smsapi.api', 'smsapi.auth', 'smsapi.blacklist.api', 'smsapi.blacklist.models', 'smsapi.client', 'smsapi.contacts.api', 'smsapi.contacts.exceptions', 'smsapi.contacts.models', 'smsapi.endpoint', 'smsapi.exception', 'smsapi.hlr.api', 'smsapi.mfa.api', 'smsapi.mfa.model', 'smsapi.mms.api', 'smsapi.models', 'smsapi.sender.api', 'smsapi.sender.models', 'smsapi.short_url.api', 'smsapi.short_url.models', 'smsapi.sms.api', 'smsapi.sms.model', 'smsapi.utils', 'smsapi.vms.api']
IMPORT_CHECK = r"(?<![\w.])(?:smsapi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SMSAPI_CLIENT_HELP = [
    "# smsapi_client - مكتبة smsapi للغة APL",
]

_SMSAPI_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _smsapi_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SMSAPI_CLIENT_CONSTS:
        return SMSAPI_CLIENT_CONSTS[word]
    if word in SMSAPI_CLIENT_FUNCS:
        return SMSAPI_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SMSAPI_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SMSAPI_CLIENT_TOKEN.sub(_smsapi_client_replace, text)
