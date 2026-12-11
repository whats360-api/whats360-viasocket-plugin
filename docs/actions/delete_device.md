# Delete Device

- key: `delete_device`
- type: action (DELETE / Remove)
- version: V1

## What it does

Deletes a device and returns {message, success}. Example: remove a test device after checking it. Device is the device id, not the phone number. Deletion is permanent: the device disappears from the dashboard, its WhatsApp session ends, and its campaigns and chats are no longer reachable through the API; the id can be reused for a new device only as a fresh, disconnected device. Disconnect Device first when you only want to stop sending.

يحذف الجهاز نهائيًا من الحساب وينهي جلسته. لا يمكن التراجع.

## Input fields

| field | label | type | required | help |
|---|---|---|---|---|
| `instance_id` | Device | dropdown | yes | Select the device to delete. Deleting removes it from your Whats360 account permanently. |

## Output fields

| path | type |
|---|---|
| `message` | str |
| `success` | bool |

## Limits / الحدود

<!-- hand-added section, keep it if this page is regenerated -->

**Deletion is permanent and takes the campaigns with it.** The device disappears from the dashboard, its WhatsApp session ends, and its campaigns and chats are no longer reachable through the API. The id can only come back as a fresh, disconnected device.
*How we know:* the published description states it.

**الحذف نهائي وبياخد الحملات معاه.** الجهاز بيختفي من لوحة التحكم، وجلسته بتنتهي، وحملاته ومحادثاته ما بقاش ينفع توصلها من الـAPI. والمعرّف ما يرجعش غير كجهاز جديد غير متصل.
*إزاي عرفنا:* الوصف المنشور بيقول كده.

**Disconnect first when you only want to stop sending.** Deleting to stop sends throws away the device's campaigns as well; Disconnect Device stops the sending and keeps everything.
*How we know:* the published descriptions of Delete and Disconnect state the difference.

**افصل الأول لو عايز توقف الإرسال بس.** الحذف علشان توقف الإرسال بيرمي حملات الجهاز كمان؛ أما Disconnect Device بيوقف الإرسال ويسيب كل حاجة.
*إزاي عرفنا:* أوصاف Delete وDisconnect المنشورة بتوضح الفرق.

**The connection field shows two chips when the connection has a title.** The value chip opens the list of connections; the title chip opens a rename box.
*How we know:* seen in the builder: the title chip opened an inline rename box, and the value chip opened the connection list.

**خانة الاتصال بتعرض شريطين لما يكون للاتصال عنوان.** شريط القيمة بيفتح لستة الاتصالات، وشريط العنوان بيفتح مربع إعادة تسمية.
*إزاي عرفنا:* اتشاف في المحرر: شريط العنوان فتح مربع إعادة تسمية، وشريط القيمة فتح لستة الاتصالات.
