# Disconnect Device

- key: `disconnect_device`
- type: action (UPDATE / Update)
- version: V1

## What it does

Disconnects a device from WhatsApp and returns {message, success}. Example: disconnect a device that is being moved to another phone. Device is the device id, not the phone number. Disconnecting logs the WhatsApp session out but keeps the device and its campaigns in the account, so it can be connected again later with a new QR scan. While disconnected, every send action on that device fails. Use Delete Device to remove it entirely.

يفصل الجهاز عن واتساب ويبقي عليه في الحساب. أي إرسال من الجهاز يفشل وهو مفصول.

## Input fields

| field | label | type | required | help |
|---|---|---|---|---|
| `instance_id` | Device | dropdown | yes | Select the device to disconnect. It stays in your Whats360 account and can be connected again later. |

## Output fields

| path | type |
|---|---|
| `message` | str |
| `success` | bool |

## Limits / الحدود

<!-- hand-added section, keep it if this page is regenerated -->

**Disconnecting logs the WhatsApp session out but keeps the device.** The device and its campaigns stay in the account, and it can be connected again with a new QR scan. Every send action on that device fails while it is disconnected.
*How we know:* the published description states both.

**الفصل بيسجّل خروج جلسة واتساب ويسيب الجهاز.** الجهاز وحملاته بيفضلوا في الحساب، وينفع يتوصل تاني بمسح QR جديد. وأي أكشن إرسال على الجهاز بيفشل وهو مفصول.
*إزاي عرفنا:* الوصف المنشور بيقول الاتنين.

**The connection field shows two chips when the connection has a title.** The value chip opens the list of connections; the title chip opens a rename box.
*How we know:* seen in the builder: the title chip opened an inline rename box, and the value chip opened the connection list.

**خانة الاتصال بتعرض شريطين لما يكون للاتصال عنوان.** شريط القيمة بيفتح لستة الاتصالات، وشريط العنوان بيفتح مربع إعادة تسمية.
*إزاي عرفنا:* اتشاف في المحرر: شريط العنوان فتح مربع إعادة تسمية، وشريط القيمة فتح لستة الاتصالات.
