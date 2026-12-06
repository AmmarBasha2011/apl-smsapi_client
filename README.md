# مكتبة smsapi_client للغة APL

مكتبة smsapi للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `smsapi`.

## التثبيت

```
عمار مكتبة تحميل smsapi_client
```

أو من داخل مشروعك:

```apl
استورد smsapi
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `smsapi`، فلازم تكون متسطبة:

```
pip install smsapi-client
```

## الكلمات اللي بتضيفها

**151 عنصراً عربياً** (الدوال: 151، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سمسابي_ابي_ابي` | `smsapi.api.Api` | دالة |
| `سمسابي_استثناء_سمس_ابي_استثناء` | `smsapi.exception.SmsApiException` | دالة |
| `سمسابي_استثناء_سمس_ابي_استثناء_فروم_قاموس` | `smsapi.exception.SmsApiException.from_dict` | دالة |
| `سمسابي_استثناء_سيند_استثناء` | `smsapi.exception.SendException` | دالة |
| `سمسابي_استثناء_سيند_استثناء_أضف_ينفاليد_رقم` | `smsapi.exception.SendException.add_invalid_number` | دالة |
| `سمسابي_استثناء_سيند_استثناء_فروم_قاموس` | `smsapi.exception.SendException.from_dict` | دالة |
| `سمسابي_استثناء_كلينت_استثناء` | `smsapi.exception.ClientException` | دالة |
| `سمسابي_استثناء_يندبوينت_استثناء` | `smsapi.exception.EndpointException` | دالة |
| `سمسابي_اكاونت_ابي_اكاونت` | `smsapi.account.api.Account` | دالة |
| `سمسابي_اكاونت_ابي_اكاونت_إنشاء_وسير` | `smsapi.account.api.Account.create_user` | دالة |
| `سمسابي_اكاونت_ابي_اكاونت_بالانك` | `smsapi.account.api.Account.balance` | دالة |
| `سمسابي_اكاونت_ابي_اكاونت_حدّث_وسير` | `smsapi.account.api.Account.update_user` | دالة |
| `سمسابي_اكاونت_ابي_اكاونت_قائمة_وسيرس` | `smsapi.account.api.Account.list_users` | دالة |
| `سمسابي_اكاونت_ابي_اكاونت_وسير` | `smsapi.account.api.Account.user` | دالة |
| `سمسابي_اكاونت_ابي_باراميتيرس_ترانسفورمير` | `smsapi.account.api.parameters_transformer` | دالة |
| `سمسابي_اكاونت_موديلس_اكاونت_بالانك_نتيجة` | `smsapi.account.models.AccountBalanceResult` | دالة |
| `سمسابي_اكاونت_موديلس_اكاونت_بالانك_نتيجة_فروم_قاموس` | `smsapi.account.models.AccountBalanceResult.from_dict` | دالة |
| `سمسابي_اكاونت_موديلس_وسير_نتيجة` | `smsapi.account.models.UserResult` | دالة |
| `سمسابي_اوث_بيرير_اوث` | `smsapi.auth.BearerAuth` | دالة |
| `سمسابي_بلاكليست_ابي_بلاكليست` | `smsapi.blacklist.api.Blacklist` | دالة |
| `سمسابي_بلاكليست_ابي_بلاكليست_أضف_فون_رقم` | `smsapi.blacklist.api.Blacklist.add_phone_number` | دالة |
| `سمسابي_بلاكليست_ابي_بلاكليست_احذف_فون_رقم` | `smsapi.blacklist.api.Blacklist.delete_phone_number` | دالة |
| `سمسابي_بلاكليست_ابي_بلاكليست_احذف_كل_فون_أرقام` | `smsapi.blacklist.api.Blacklist.delete_all_phone_numbers` | دالة |
| `سمسابي_بلاكليست_ابي_بلاكليست_قائمة_فون_أرقام` | `smsapi.blacklist.api.Blacklist.list_phone_numbers` | دالة |
| `سمسابي_بلاكليست_موديلس_بلاكليست_فون_رقم` | `smsapi.blacklist.models.BlacklistPhoneNumber` | دالة |
| `سمسابي_سمس_ابي_احذف_سمس_بارامس_ترانسفورمير` | `smsapi.sms.api.delete_sms_params_transformer` | دالة |
| `سمسابي_سمس_ابي_باراميتيرس_ترانسفورمير` | `smsapi.sms.api.parameters_transformer` | دالة |
| `سمسابي_سمس_ابي_سمس` | `smsapi.sms.api.Sms` | دالة |
| `سمسابي_سمس_ابي_سمس_احذف_ستشيدوليد` | `smsapi.sms.api.Sms.remove_scheduled` | دالة |
| `سمسابي_سمس_ابي_سمس_سيند` | `smsapi.sms.api.Sms.send` | دالة |
| `سمسابي_سمس_ابي_سمس_سيند_إلى_جمّع` | `smsapi.sms.api.Sms.send_to_group` | دالة |
| `سمسابي_سمس_ابي_سمس_سيند_فاست` | `smsapi.sms.api.Sms.send_fast` | دالة |
| `سمسابي_سمس_ابي_سمس_سيند_فلاش` | `smsapi.sms.api.Sms.send_flash` | دالة |
| `سمسابي_سمس_موديل_سمس_سيند_نتيجة` | `smsapi.sms.model.SmsSendResult` | دالة |
| `سمسابي_سمس_موديل_سمس_سيند_نتيجة_بارس` | `smsapi.sms.model.SmsSendResult.parse` | دالة |
| `سمسابي_سيندير_ابي_باراميتيرس_ترانسفورمير` | `smsapi.sender.api.parameters_transformer` | دالة |
| `سمسابي_سيندير_ابي_سيندير` | `smsapi.sender.api.Sender` | دالة |
| `سمسابي_سيندير_ابي_سيندير_أضف` | `smsapi.sender.api.Sender.add` | دالة |
| `سمسابي_سيندير_ابي_سيندير_احذف` | `smsapi.sender.api.Sender.remove` | دالة |
| `سمسابي_سيندير_ابي_سيندير_افتراضي` | `smsapi.sender.api.Sender.default` | دالة |
| `سمسابي_سيندير_ابي_سيندير_تشيك` | `smsapi.sender.api.Sender.check` | دالة |
| `سمسابي_سيندير_ابي_سيندير_قائمة` | `smsapi.sender.api.Sender.list` | دالة |
| `سمسابي_سيندير_موديلس_سيندير_اسم_سوكسيس_نتيجة` | `smsapi.sender.models.SenderNameSuccessResult` | دالة |
| `سمسابي_سيندير_موديلس_سيندير_اسم_نتيجة` | `smsapi.sender.models.SenderNameResult` | دالة |
| `سمسابي_شورت_ورل_ابي_باراميتيرس_ترانسفورمير` | `smsapi.short_url.api.parameters_transformer` | دالة |
| `سمسابي_شورت_ورل_ابي_شورت_ورل` | `smsapi.short_url.api.ShortUrl` | دالة |
| `سمسابي_شورت_ورل_ابي_شورت_ورل_إنشاء_شورت_ورل` | `smsapi.short_url.api.ShortUrl.create_short_url` | دالة |
| `سمسابي_شورت_ورل_ابي_شورت_ورل_احذف_شورت_ورل` | `smsapi.short_url.api.ShortUrl.remove_short_url` | دالة |
| `سمسابي_شورت_ورل_ابي_شورت_ورل_جلب_شورت_ورل` | `smsapi.short_url.api.ShortUrl.get_short_url` | دالة |
| `سمسابي_شورت_ورل_ابي_شورت_ورل_جلب_كليكس` | `smsapi.short_url.api.ShortUrl.get_clicks` | دالة |
| `سمسابي_شورت_ورل_ابي_شورت_ورل_جلب_كليكس_حسب_موبيل_ديفيك` | `smsapi.short_url.api.ShortUrl.get_clicks_by_mobile_device` | دالة |
| `سمسابي_شورت_ورل_ابي_شورت_ورل_حدّث_شورت_ورل` | `smsapi.short_url.api.ShortUrl.update_short_url` | دالة |
| `سمسابي_شورت_ورل_ابي_شورت_ورل_قائمة_شورت_ورلس` | `smsapi.short_url.api.ShortUrl.list_short_urls` | دالة |
| `سمسابي_شورت_ورل_ابي_كليكس_باراميتيرس_ترانسفورمير` | `smsapi.short_url.api.clicks_parameters_transformer` | دالة |
| `سمسابي_شورت_ورل_موديلس_شورت_ورل` | `smsapi.short_url.models.ShortUrl` | دالة |
| `سمسابي_شورت_ورل_موديلس_شورت_ورل_كليك` | `smsapi.short_url.models.ShortUrlClick` | دالة |
| `سمسابي_شورت_ورل_موديلس_شورت_ورل_كليك_حسب_موبيل_ديفيك` | `smsapi.short_url.models.ShortUrlClickByMobileDevice` | دالة |
| `سمسابي_شورت_ورل_موديلس_شورت_ورل_كليك_حسب_موبيل_ديفيك_فروم_قاموس` | `smsapi.short_url.models.ShortUrlClickByMobileDevice.from_dict` | دالة |
| `سمسابي_شورت_ورل_موديلس_شورت_ورل_كليك_فروم_قاموس` | `smsapi.short_url.models.ShortUrlClick.from_dict` | دالة |
| `سمسابي_شورت_ورل_موديلس_شورت_ورل_كليك_ميساج` | `smsapi.short_url.models.ShortUrlClickMessage` | دالة |
| `سمسابي_فمس_ابي_احذف_سمس_بارامس_ترانسفورمير` | `smsapi.vms.api.delete_sms_params_transformer` | دالة |
| `سمسابي_فمس_ابي_باراميتيرس_ترانسفورمير` | `smsapi.vms.api.parameters_transformer` | دالة |
| `سمسابي_فمس_ابي_فمس` | `smsapi.vms.api.Vms` | دالة |
| `سمسابي_فمس_ابي_فمس_احذف_ستشيدوليد` | `smsapi.vms.api.Vms.remove_scheduled` | دالة |
| `سمسابي_فمس_ابي_فمس_سيند` | `smsapi.vms.api.Vms.send` | دالة |
| `سمسابي_فمس_ابي_فمس_سيند_إلى_جمّع` | `smsapi.vms.api.Vms.send_to_group` | دالة |
| `سمسابي_كلينت_سمس_ابي_بج_كلينت` | `smsapi.client.SmsApiBgClient` | دالة |
| `سمسابي_كلينت_سمس_ابي_بل_كلينت` | `smsapi.client.SmsApiPlClient` | دالة |
| `سمسابي_كلينت_سمس_ابي_سويدين_كلينت` | `smsapi.client.SmsApiSwedenClient` | دالة |
| `سمسابي_كلينت_سمس_ابي_كوم_كلينت` | `smsapi.client.SmsApiComClient` | دالة |
| `سمسابي_كلينت_كلينت` | `smsapi.client.Client` | دالة |
| `سمسابي_كونتاكتس_ابي_كونتاكتس` | `smsapi.contacts.api.Contacts` | دالة |
| `سمسابي_كونتاكتس_ابي_كونتاكتس_إنشاء_جمّع` | `smsapi.contacts.api.Contacts.create_group` | دالة |
| `سمسابي_كونتاكتس_ابي_كونتاكتس_إنشاء_جمّع_بيرميسيون` | `smsapi.contacts.api.Contacts.create_group_permission` | دالة |
| `سمسابي_كونتاكتس_ابي_كونتاكتس_إنشاء_كوستوم_فيلد` | `smsapi.contacts.api.Contacts.create_custom_field` | دالة |
| `سمسابي_كونتاكتس_ابي_كونتاكتس_إنشاء_كونتاكت` | `smsapi.contacts.api.Contacts.create_contact` | دالة |
| `سمسابي_كونتاكتس_ابي_كونتاكتس_احذف_جمّع` | `smsapi.contacts.api.Contacts.delete_group` | دالة |
| `سمسابي_كونتاكتس_ابي_كونتاكتس_احذف_كوستوم_فيلد` | `smsapi.contacts.api.Contacts.delete_custom_field` | دالة |
| `سمسابي_كونتاكتس_ابي_كونتاكتس_احذف_كونتاكت` | `smsapi.contacts.api.Contacts.delete_contact` | دالة |
| `سمسابي_كونتاكتس_ابي_كونتاكتس_احذف_وسير_جمّع_بيرميسيون` | `smsapi.contacts.api.Contacts.delete_user_group_permission` | دالة |
| `سمسابي_كونتاكتس_ابي_كونتاكتس_بين_كونتاكت_إلى_جمّع` | `smsapi.contacts.api.Contacts.pin_contact_to_group` | دالة |
| `سمسابي_كونتاكتس_ابي_كونتاكتس_جلب_جمّع` | `smsapi.contacts.api.Contacts.get_group` | دالة |
| `سمسابي_كونتاكتس_ابي_كونتاكتس_جلب_كونتاكت` | `smsapi.contacts.api.Contacts.get_contact` | دالة |
| `سمسابي_كونتاكتس_ابي_كونتاكتس_حدّث_جمّع` | `smsapi.contacts.api.Contacts.update_group` | دالة |
| `سمسابي_كونتاكتس_ابي_كونتاكتس_حدّث_كوستوم_فيلد` | `smsapi.contacts.api.Contacts.update_custom_field` | دالة |
| `سمسابي_كونتاكتس_ابي_كونتاكتس_حدّث_كونتاكت` | `smsapi.contacts.api.Contacts.update_contact` | دالة |
| `سمسابي_كونتاكتس_ابي_كونتاكتس_حدّث_وسير_جمّع_بيرميسيون` | `smsapi.contacts.api.Contacts.update_user_group_permission` | دالة |
| `سمسابي_كونتاكتس_ابي_كونتاكتس_ريستور_كونتاكتس_ين_تراش` | `smsapi.contacts.api.Contacts.restore_contacts_in_trash` | دالة |
| `سمسابي_كونتاكتس_ابي_كونتاكتس_عدد_كونتاكتس_ين_تراش` | `smsapi.contacts.api.Contacts.count_contacts_in_trash` | دالة |
| `سمسابي_كونتاكتس_ابي_كونتاكتس_قائمة_جراوبس` | `smsapi.contacts.api.Contacts.list_groups` | دالة |
| `سمسابي_كونتاكتس_ابي_كونتاكتس_قائمة_جمّع_بيرميسيونس` | `smsapi.contacts.api.Contacts.list_group_permissions` | دالة |
| `سمسابي_كونتاكتس_ابي_كونتاكتس_قائمة_كوستوم_فيلدس` | `smsapi.contacts.api.Contacts.list_custom_fields` | دالة |
| `سمسابي_كونتاكتس_ابي_كونتاكتس_قائمة_كونتاكت_جراوبس` | `smsapi.contacts.api.Contacts.list_contact_groups` | دالة |
| `سمسابي_كونتاكتس_ابي_كونتاكتس_قائمة_كونتاكتس` | `smsapi.contacts.api.Contacts.list_contacts` | دالة |
| `سمسابي_كونتاكتس_ابي_كونتاكتس_قائمة_وسير_جمّع_بيرميسيونس` | `smsapi.contacts.api.Contacts.list_user_group_permissions` | دالة |
| `سمسابي_كونتاكتس_ابي_كونتاكتس_كلين_تراش` | `smsapi.contacts.api.Contacts.clean_trash` | دالة |
| `سمسابي_كونتاكتس_ابي_كونتاكتس_كونتاكت_هل_ين_جمّع` | `smsapi.contacts.api.Contacts.contact_is_in_group` | دالة |
| `سمسابي_كونتاكتس_ابي_كونتاكتس_ونبين_كونتاكت_فروم_جمّع` | `smsapi.contacts.api.Contacts.unpin_contact_from_group` | دالة |
| `سمسابي_كونتاكتس_ابي_كونتاكتس_ونبين_كونتاكت_فروم_جمّع_حسب_كويري` | `smsapi.contacts.api.Contacts.unpin_contact_from_group_by_query` | دالة |
| `سمسابي_كونتاكتس_موديلس_جمّع_بيرميسيون_موديل` | `smsapi.contacts.models.GroupPermissionModel` | دالة |
| `سمسابي_كونتاكتس_موديلس_جمّع_موديل` | `smsapi.contacts.models.GroupModel` | دالة |
| `سمسابي_كونتاكتس_موديلس_جمّع_موديل_فروم_قاموس` | `smsapi.contacts.models.GroupModel.from_dict` | دالة |
| `سمسابي_كونتاكتس_موديلس_كوستوم_فيلد_موديل` | `smsapi.contacts.models.CustomFieldModel` | دالة |
| `سمسابي_كونتاكتس_موديلس_كونتاكت_موديل` | `smsapi.contacts.models.ContactModel` | دالة |
| `سمسابي_كونتاكتس_يكسيبتيونس_كونتاكتس_استثناء` | `smsapi.contacts.exceptions.ContactsException` | دالة |
| `سمسابي_كونتاكتس_يكسيبتيونس_كونتاكتس_استثناء_فروم_قاموس` | `smsapi.contacts.exceptions.ContactsException.from_dict` | دالة |
| `سمسابي_مس_ابي_احذف_سمس_بارامس_ترانسفورمير` | `smsapi.mms.api.delete_sms_params_transformer` | دالة |
| `سمسابي_مس_ابي_باراميتيرس_ترانسفورمير` | `smsapi.mms.api.parameters_transformer` | دالة |
| `سمسابي_مس_ابي_مس` | `smsapi.mms.api.Mms` | دالة |
| `سمسابي_مس_ابي_مس_احذف_ستشيدوليد` | `smsapi.mms.api.Mms.remove_scheduled` | دالة |
| `سمسابي_مس_ابي_مس_سيند` | `smsapi.mms.api.Mms.send` | دالة |
| `سمسابي_مس_ابي_مس_سيند_إلى_جمّع` | `smsapi.mms.api.Mms.send_to_group` | دالة |
| `سمسابي_مفا_ابي_باراميتيرس_ترانسفورمير` | `smsapi.mfa.api.parameters_transformer` | دالة |
| `سمسابي_مفا_ابي_مفا` | `smsapi.mfa.api.Mfa` | دالة |
| `سمسابي_مفا_ابي_مفا_سيند_مفا` | `smsapi.mfa.api.Mfa.send_mfa` | دالة |
| `سمسابي_مفا_ابي_مفا_فيريفي_مفا` | `smsapi.mfa.api.Mfa.verify_mfa` | دالة |
| `سمسابي_مفا_موديل_سمس_MFA_سيند_نتيجة` | `smsapi.mfa.model.SmsMFASendResult` | دالة |
| `سمسابي_مفا_موديل_سمس_MFA_سيند_نتيجة_بارس` | `smsapi.mfa.model.SmsMFASendResult.parse` | دالة |
| `سمسابي_مفا_موديل_سمس_MFA_فيريفي_نتيجة` | `smsapi.mfa.model.SmsMFAVerifyResult` | دالة |
| `سمسابي_مفا_موديل_سمس_MFA_فيريفي_نتيجة_بارس` | `smsapi.mfa.model.SmsMFAVerifyResult.parse` | دالة |
| `سمسابي_موديلس_احذف_ميساج_نتيجة` | `smsapi.models.RemoveMessageResult` | دالة |
| `سمسابي_موديلس_سيند_نتيجة` | `smsapi.models.SendResult` | دالة |
| `سمسابي_موديلس_موديل` | `smsapi.models.Model` | دالة |
| `سمسابي_موديلس_موديل_فروم_قاموس` | `smsapi.models.Model.from_dict` | دالة |
| `سمسابي_موديلس_موديل_كوليكتيون` | `smsapi.models.ModelCollection` | دالة |
| `سمسابي_موديلس_موديل_كوليكتيون_التالي` | `smsapi.models.ModelCollection.next` | دالة |
| `سمسابي_موديلس_موديل_كوليكتيون_بارس` | `smsapi.models.ModelCollection.parse` | دالة |
| `سمسابي_موديلس_نتيجة_كوليكتيون` | `smsapi.models.ResultCollection` | دالة |
| `سمسابي_موديلس_نتيجة_كوليكتيون_التالي` | `smsapi.models.ResultCollection.next` | دالة |
| `سمسابي_موديلس_نتيجة_كوليكتيون_بارس` | `smsapi.models.ResultCollection.parse` | دالة |
| `سمسابي_موديلس_هيدير_ديريكت_نتيجة` | `smsapi.models.HeaderDirectResult` | دالة |
| `سمسابي_موديلس_هيدير_ديريكت_نتيجة_فروم_قاموس` | `smsapi.models.HeaderDirectResult.from_dict` | دالة |
| `سمسابي_موديلس_ينفاليد_رقم` | `smsapi.models.InvalidNumber` | دالة |
| `سمسابي_موديلس_ينفاليد_رقم_فروم_قاموس` | `smsapi.models.InvalidNumber.from_dict` | دالة |
| `سمسابي_هلر_ابي_باراميتيرس_ترانسفورمير` | `smsapi.hlr.api.parameters_transformer` | دالة |
| `سمسابي_هلر_ابي_هلر` | `smsapi.hlr.api.Hlr` | دالة |
| `سمسابي_هلر_ابي_هلر_تشيك_رقم` | `smsapi.hlr.api.Hlr.check_number` | دالة |
| `سمسابي_هلر_ابي_هلر_نتيجة` | `smsapi.hlr.api.HlrResult` | دالة |
| `سمسابي_وتيلس_اربط_بارامس` | `smsapi.utils.join_params` | دالة |
| `سمسابي_وتيلس_ثابت_وفسيت` | `smsapi.utils.FixedOffset` | دالة |
| `سمسابي_وتيلس_ثابت_وفسيت_تزنام` | `smsapi.utils.FixedOffset.tzname` | دالة |
| `سمسابي_وتيلس_ثابت_وفسيت_دست` | `smsapi.utils.FixedOffset.dst` | دالة |
| `سمسابي_وتيلس_ثابت_وفسيت_وتكوفسيت` | `smsapi.utils.FixedOffset.utcoffset` | دالة |
| `سمسابي_وتيلس_حدّث_قاموس` | `smsapi.utils.update_dict` | دالة |
| `سمسابي_وتيلس_صفّي_قاموس` | `smsapi.utils.filter_dict` | دالة |
| `سمسابي_وتيلس_قاموس_ريبلاك` | `smsapi.utils.dict_replace` | دالة |
| `سمسابي_وتيلس_كونفيرت_إلى_وتف_8_نص` | `smsapi.utils.convert_to_utf8_str` | دالة |
| `سمسابي_وتيلس_كونفيرت_تاريخ_نص_إلى_تاريخ` | `smsapi.utils.convert_date_str_to_date` | دالة |
| `سمسابي_وتيلس_كونفيرت_يسو_8601_نص_إلى_تاريخ_ووقت` | `smsapi.utils.convert_iso8601_str_to_datetime` | دالة |
| `سمسابي_وتيلس_هل_هتب_سوكسيس` | `smsapi.utils.is_http_success` | دالة |
| `سمسابي_يندبوينت_بيند_ابي_يندبوينت` | `smsapi.endpoint.bind_api_endpoint` | دالة |
