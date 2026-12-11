# Connect Device

- key: `connect_device`
- type: action (UPDATE / Update)
- version: V1

## What it does

Starts the connection of a device and returns {qr, phone, status, success}. Example: run it on a new device, then poll Get Device Status until status is connected. Device is the device id, not the phone number. The answer is usually status qr_pending with an empty qr, and the QR itself comes from Get Device QR Code or the dashboard; a device that is already connected answers without a QR. Connecting does not send any message.

يبدأ ربط الجهاز ويعيد حالته. عادة تكون qr_pending ويُقرأ رمز QR من Get Device QR Code أو من لوحة التحكم.

## Input fields

| field | label | type | required | help |
|---|---|---|---|---|
| `instance_id` | Device | dropdown | yes | Select the device to connect. It must be a device in your Whats360 account. |

## Output fields

| path | type |
|---|---|
| `message` | str |
| `success` | bool |

## Limits / الحدود

<!-- hand-added section, keep it if this page is regenerated -->

**It usually answers qr_pending with an empty qr.** The QR itself comes from Get Device QR Code or the dashboard, so a flow reads the code there and polls Get Device Status until status is connected. A device that is already connected answers without a QR, and connecting sends no message.
*How we know:* the published description states it.

**عادة بيرد qr_pending مع qr فاضي.** رمز QR نفسه بييجي من Get Device QR Code أو من لوحة التحكم، فالفلو بيقرا الكود من هناك ويعمل poll على Get Device Status لحد ما الحالة تبقى connected. والجهاز المتصل بالفعل بيرد من غير QR، والتوصيل ما بيبعتش أي رسالة.
*إزاي عرفنا:* الوصف المنشور بيقول كده.

**The connection field shows two chips when the connection has a title.** The value chip opens the list of connections; the title chip opens a rename box.
*How we know:* seen in the builder: the title chip opened an inline rename box, and the value chip opened the connection list.

**خانة الاتصال بتعرض شريطين لما يكون للاتصال عنوان.** شريط القيمة بيفتح لستة الاتصالات، وشريط العنوان بيفتح مربع إعادة تسمية.
*إزاي عرفنا:* اتشاف في المحرر: شريط العنوان فتح مربع إعادة تسمية، وشريط القيمة فتح لستة الاتصالات.
