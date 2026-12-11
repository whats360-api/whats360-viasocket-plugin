# Get Device Status

- key: `get_device_status`
- type: action (GET / Search)
- version: V1

## What it does

Reads one device and returns connected, logged_in, status, phone, push_name and name. Example: check it before sending so a flow can stop when the device is disconnected instead of failing at the send. Device is the Whats360 device id from List Devices (the device id your account lists in this account), not the phone number and not the chat recipient. Returns status disconnected, qr_pending or connected; qr_pending means the device still needs a QR scan. This is a read: it changes nothing.

يقرأ حالة جهاز واحد ويعيد هل هو متصل ومسجل الدخول، مع الاسم واسم العرض.

## Input fields

| field | label | type | required | help |
|---|---|---|---|---|
| `instance_id` | Device | dropdown | yes | Select the device to check. |

## Output fields

| path | type |
|---|---|
| `id` | str |
| `name` | str |
| `phone` | str |
| `status` | str |
| `success` | bool |
| `connected` | bool |
| `logged_in` | bool |
| `push_name` | str |

## Limits / الحدود

<!-- hand-added section, keep it if this page is regenerated -->

**Status is one of three values, and qr_pending means it cannot send yet.** disconnected, qr_pending or connected. A device that is logged in but not yet scanned answers qr_pending, so check `connected` rather than assuming any answer means ready.
*How we know:* the published description states the three values.

**الحالة واحدة من تلات، وqr_pending معناها إنه ما يقدرش يبعت لسه.** disconnected أو qr_pending أو connected. والجهاز اللي مسجل دخول بس ما اتعملهوش مسح بيرد qr_pending، فاتأكد من `connected` بدل ما تفترض إن أي رد معناه جاهز.
*إزاي عرفنا:* الوصف المنشور بيقول التلات قيم.

**It is a read, and it is the right guard before a send.** Nothing changes and nothing sends. Checking it first lets a flow stop with a clear reason instead of failing at the send node.
*How we know:* the published description states it.

**قراءة بس، وهي الحارس الصح قبل الإرسال.** ما بتغيّر وما بتبعتش حاجة. والتحقق منها الأول بيخلي الفلو يقف بسبب واضح بدل ما يفشل في نود الإرسال.
*إزاي عرفنا:* الوصف المنشور بيقول كده.

**The connection field shows two chips when the connection has a title.** The value chip opens the list of connections; the title chip opens a rename box.
*How we know:* seen in the builder: the title chip opened an inline rename box, and the value chip opened the connection list.

**خانة الاتصال بتعرض شريطين لما يكون للاتصال عنوان.** شريط القيمة بيفتح لستة الاتصالات، وشريط العنوان بيفتح مربع إعادة تسمية.
*إزاي عرفنا:* اتشاف في المحرر: شريط العنوان فتح مربع إعادة تسمية، وشريط القيمة فتح لستة الاتصالات.
