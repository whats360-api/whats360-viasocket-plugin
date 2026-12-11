# Get Device QR Code

- key: `get_device_qr`
- type: action (GET / Search)
- version: V1

## What it does

Returns the QR code of one device as {qr, status, success}. Example: a flow that creates a device runs this, shows qr to the operator, and polls Get Device Status until status becomes connected. qr is null when the device is already connected, so a null value means nothing to scan, not an error. Device is the device id from List Devices. This is a read: it changes nothing and starts nothing.

يعيد رمز QR لجهاز واحد مع حالته، وqr يكون null عندما يكون الجهاز متصلًا بالفعل.

## Input fields

| field | label | type | required | help |
|---|---|---|---|---|
| `instance_id` | Device | dropdown | yes | Select the device to get the QR code for. |

## Output fields

| path | type |
|---|---|
| `qr` | null |
| `status` | str |
| `success` | bool |

## Limits / الحدود

<!-- hand-added section, keep it if this page is regenerated -->

**A null qr is not an error.** It means the device is already connected, so there is nothing to scan. A flow that shows the code to an operator should branch on null instead of treating it as a failure.
*How we know:* the published description states it.

**الـqr الفاضي مش خطأ.** معناه إن الجهاز متصل بالفعل، فمفيش حاجة تتعملها مسح. والفلو اللي بيعرض الكود على مشغّل لازم يفرّع على الحالة دي بدل ما يعتبرها فشل.
*إزاي عرفنا:* الوصف المنشور بيقول كده.

**It is a read: it starts nothing and changes nothing.** The code comes from here or from the dashboard; Connect Device is what begins the connection.
*How we know:* the published description states it.

**قراءة: ما بتبدأش وما بتغيّرش حاجة.** الكود بييجي من هنا أو من لوحة التحكم؛ وConnect Device هي اللي بتبدأ التوصيل.
*إزاي عرفنا:* الوصف المنشور بيقول كده.

**The connection field shows two chips when the connection has a title.** The value chip opens the list of connections; the title chip opens a rename box.
*How we know:* seen in the builder: the title chip opened an inline rename box, and the value chip opened the connection list.

**خانة الاتصال بتعرض شريطين لما يكون للاتصال عنوان.** شريط القيمة بيفتح لستة الاتصالات، وشريط العنوان بيفتح مربع إعادة تسمية.
*إزاي عرفنا:* اتشاف في المحرر: شريط العنوان فتح مربع إعادة تسمية، وشريط القيمة فتح لستة الاتصالات.
