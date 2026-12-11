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

**In the Connection field, click the connection itself, the one showing the key or the email.** That opens the list of every connection on this plug; pick one and save, and it is stored on that node only. The chip next to it opens a rename box for the connection, not the choice of connection.

«لاختيار الاتصال: في خانة الاتصال، دوس على الاتصال نفسه، اللي مكتوب فيه المفتاح أو الإيميل. ده بيفتح قائمة كل الاتصالات المسجلة على البلاجن، تختار واحد وتحفظ، والاتصال بيتثبت على النود دي لوحدها. والشريحة اللي جنبه بتفتح إعادة تسمية الاتصال، مش اختياره.»
