# List Devices

- key: `list_devices`
- type: action (GET / List All)
- version: V1

## What it does

Lists every Whats360 device in the account and returns data.count plus data.instances, each with id, name, phone, status, auto_connect and unread counts. Example: run it once at the start of a flow to get the device id, then pass that id to Send Text Message instead of hardcoding it. This is a read: it changes nothing and sends nothing. Optional Response Fields narrows the returned columns; leave it empty to get all of them. Use Get Device Status when you already know the device id and need only its connection state.

يسرد كل أجهزة Whats360 في الحساب مع المعرّف والاسم والرقم والحالة، ولا يغير أي شيء.

## Input fields

| field | label | type | required | help |
|---|---|---|---|---|
| `response_fields` | Response Fields | multiselect | no | Select the fields to return. Leave empty to return every field. |

## Output fields

| path | type |
|---|---|
| `data.count` | int |
| `data.success` | bool |
| `data.instances[].id` | str |
| `data.instances[].name` | str |
| `data.instances[].phone` | str |
| `data.instances[].status` | str |
| `data.instances[].channel` | str |
| `data.instances[].created_at` | int |
| `data.instances[].unread_msgs` | int |
| `data.instances[].auto_connect` | bool |
| `data.instances[].unread_chats` | int |
| `message` | null |

## Limits / الحدود

<!-- hand-added section, keep it if this page is regenerated -->

**It lists every device on the account, including one that still needs a QR scan.** A device in qr_pending appears in the list, so the list is not proof a device can send. Read its status before you use its id in a send node.
*How we know:* the live Device field lists every device of the account, including a qr_pending one.

**بيسرد كل أجهزة الحساب، حتى اللي لسه محتاج مسح QR.** الجهاز اللي في حالة qr_pending بيظهر في اللستة، فاللستة مش دليل إن الجهاز يقدر يبعت. اقرا حالته قبل ما تستخدم معرّفه في نود إرسال.
*إزاي عرفنا:* خانة Device الحقيقية بتعرض كل أجهزة الحساب، حتى اللي حالتها qr_pending.

**An unknown device id does not error on the Whats360 API.** It can fall back to another device on the same token, so a wrong id may send from the wrong number rather than fail. Read the id from this action instead of hardcoding it.
*How we know:* the app's known limitations record this behaviour.

**معرّف جهاز غلط ما بيرجعش خطأ في API Whats360.** ممكن يقع على جهاز تاني على نفس التوكن، فالمعرّف الغلط ممكن يبعت من رقم غلط بدل ما يفشل. اقرا المعرّف من الأكشن دي بدل ما تكتبه ثابت.
*إزاي عرفنا:* حدود التطبيق المعروفة مسجلة السلوك ده.
