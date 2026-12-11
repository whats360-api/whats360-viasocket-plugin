# Add Campaign Recipients

- key: `add_campaign_recipients`
- type: action (CREATE / Add)
- version: V1

## What it does

Adds recipients to an existing campaign and returns {added, success}. Example: create the campaign, then add [{"phone":"201234567890","name":"Ahmed"}] before starting it. Recipients accepts a JSON array of objects with a phone field, or a plain list of numbers separated by commas, spaces or semicolons; every phone needs the country code without +. Campaign is the campaign id, not its name, and the campaign must belong to the same device. Adding recipients does not send; Start Campaign sends. Adding to a campaign that already ran adds more people to the same campaign.

يضيف مستقبلين إلى حملة قائمة ويعيد عدد من أُضيف. الإضافة لا ترسل شيئًا، الإرسال يبدأ بـ Start Campaign.

## Input fields

| field | label | type | required | help |
|---|---|---|---|---|
| `instance_id` | Device | dropdown | yes | Select the device the campaign runs on. |
| `campaign_id` | Campaign | dropdown | yes | Select the campaign. |
| `recipients` | Recipients | string | yes | Enter the recipients as a JSON array; phone is required. Example: [{"phone":"201234567890","name":"Ahmed"}] |

## Output fields

| path | type |
|---|---|
| `message` | str |
| `success` | bool |

## Limits / الحدود

<!-- hand-added section, keep it if this page is regenerated -->

**The recipients field is typed as a string, so a sheet range has to become a string first.** The action parses a JSON array of objects with a phone field, or numbers separated by commas, spaces or semicolons. A Google Sheet range arrives as rows, not as that string, so the flow has to build the string before the call.
*How we know:* the field's stored help gives the JSON array form, and a call with three recipients came back `added: 3`.

**إرسال المستقبلين كخانة نصية، فصفوف الشيت لازم تتحول لنص الأول.** الأكشن بتقرا JSON array من objects فيها phone، أو أرقام مفصولة بفواصل أو مسافات أو فواصل منقوطة. ونطاق شيت جوجل بييجي صفوف مش النص ده، فالفلو لازم يبني النص قبل النداء.
*إزاي عرفنا:* مساعدة الحقل المحفوظة بتدي شكل الـJSON array، ونداء بتلات مستقبلين رجع `added: 3`.

**Adding does not send, and the campaign must belong to the same device.** Start Campaign is what sends. A campaign id from another device is refused, so the device field and the campaign must agree.
*How we know:* the published description states both.

**الإضافة ما بتبعتش، والحملة لازم تكون على نفس الجهاز.** الإرسال بيبدأ بـStart Campaign. ومعرّف حملة من جهاز تاني بيترفض، فخانة الجهاز والحملة لازم يتفقوا.
*إزاي عرفنا:* الوصف المنشور بيقول الاتنين.

**Every phone needs the country code, without a plus.** The action answers how many were added, not which of them are deliverable; a failed send shows up later in the campaign's own counters.
*How we know:* the published field description states the format, and the response carries `added` and `success` only.

**كل رقم محتاج كود الدولة من غير زائد.** الأكشن بترد بعدد اللي اتضاف، مش بأنهي أرقام قابلة للتوصيل؛ والفشل بيظهر بعدها في عدادات الحملة نفسها.
*إزاي عرفنا:* وصف الحقل المنشور بيقول الصيغة، والرد فيه `added` و`success` بس.

**In the Connection field, click the connection itself, the one showing the key or the email.** That opens the list of every connection on this plug; pick one and save, and it is stored on that node only. The chip next to it opens a rename box for the connection, not the choice of connection.

«لاختيار الاتصال: في خانة الاتصال، دوس على الاتصال نفسه، اللي مكتوب فيه المفتاح أو الإيميل. ده بيفتح قائمة كل الاتصالات المسجلة على البلاجن، تختار واحد وتحفظ، والاتصال بيتثبت على النود دي لوحدها. والشريحة اللي جنبه بتفتح إعادة تسمية الاتصال، مش اختياره.»
