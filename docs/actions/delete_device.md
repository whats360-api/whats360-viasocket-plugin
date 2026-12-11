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

**In the Connection field, click the connection itself, the one showing the key or the email.** That opens the list of every connection on this plug; pick one and save, and it is stored on that node only. The chip next to it opens a rename box for the connection, not the choice of connection.

«لاختيار الاتصال: في خانة الاتصال، دوس على الاتصال نفسه، اللي مكتوب فيه المفتاح أو الإيميل. ده بيفتح قائمة كل الاتصالات المسجلة على البلاجن، تختار واحد وتحفظ، والاتصال بيتثبت على النود دي لوحدها. والشريحة اللي جنبه بتفتح إعادة تسمية الاتصال، مش اختياره.»
