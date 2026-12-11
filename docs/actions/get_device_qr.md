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

**In the Connection field, click the connection itself, the one showing the key or the email.** That opens the list of every connection on this plug; pick one and save, and it is stored on that node only. The chip next to it opens a rename box for the connection, not the choice of connection.

«لاختيار الاتصال: في خانة الاتصال، دوس على الاتصال نفسه، اللي مكتوب فيه المفتاح أو الإيميل. ده بيفتح قائمة كل الاتصالات المسجلة على البلاجن، تختار واحد وتحفظ، والاتصال بيتثبت على النود دي لوحدها. والشريحة اللي جنبه بتفتح إعادة تسمية الاتصال، مش اختياره.»
