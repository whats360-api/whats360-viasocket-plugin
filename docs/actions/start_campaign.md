# Start Campaign

- key: `start_campaign`
- type: action (UPDATE / Update)
- version: V1

## What it does

Starts a campaign and returns {message, success}. Example: after the campaign has recipients, run this and then poll Get Campaign Status until it completes. Campaign is the campaign id from Create Campaign, not the campaign name. A campaign with no recipients fails with "Campaign has no recipients", so add recipients first. Starting a paused campaign is the same call as starting a draft one; use Resume Campaign for a paused campaign you want to continue. This is the action that actually sends messages to every recipient in the campaign.

يرسل كل مستقبلي الحملة ويبدأ التنفيذ. لا يعمل إذا لم يكن للحملة مستقبلون.

## Input fields

| field | label | type | required | help |
|---|---|---|---|---|
| `instance_id` | Device | dropdown | yes | Select the device the campaign runs on. |
| `campaign_id` | Campaign | dropdown | yes | Select the campaign. |

## Output fields

| path | type |
|---|---|
| `message` | str |
| `success` | bool |

## Limits and traps / الحدود والمصايد

<!-- hand-added section, keep it if this page is regenerated -->

**Only one campaign runs per device at a time.** A second start on the same device is refused, so a flow that starts campaigns for several lists has to wait for the first one to finish (poll Get Campaign Status) before starting the next.
*How we know:* a second Start Campaign on the same device while the first was running came back refused, and the run only continued after the first campaign completed.

**تشغيل حملة واحدة بس على الجهاز في نفس الوقت.** تشغيل حملة تانية على نفس الجهاز بيترفض، فأي فلو بيشغّل حملات لقوايم مختلفة لازم يستنى الأولى تخلص (بمتابعة Get Campaign Status) قبل ما يبدأ اللي بعدها.
*إزاي عرفنا:* تشغيل Start Campaign تاني على نفس الجهاز والأولى شغالة رجع مرفوض، والتشغيل كمّل بعد ما الحملة الأولى خلصت.

**Start Campaign returns a message and success, with no message ids.** Per-message ids exist only in the outgoing-message webhook, so a flow that needs to know which message reached which number reads them there, not from this action.
*How we know:* the published response carries `message` and `success` only, and the outgoing-message webhook payload carries `message_id` per message.

**Start Campaign بيرجع رسالة ونجاح بس، من غير معرّفات رسايل.** معرّفات الرسايل الفردية موجودة في ويب هوك الرسائل الصادرة بس، فأي فلو محتاج يعرف أي رسالة وصلت لأي رقم يقراها من هناك، مش من الأكشن دي.
*إزاي عرفنا:* الرد المنشور فيه `message` و`success` بس، وويب هوك الرسائل الصادرة فيه `message_id` لكل رسالة.

**In the Connection field, click the connection itself, the one showing the key or the email.** That opens the list of every connection on this plug; pick one and save, and it is stored on that node only. The chip next to it opens a rename box for the connection, not the choice of connection.

«لاختيار الاتصال: في خانة الاتصال، دوس على الاتصال نفسه، اللي مكتوب فيه المفتاح أو الإيميل. ده بيفتح قائمة كل الاتصالات المسجلة على البلاجن، تختار واحد وتحفظ، والاتصال بيتثبت على النود دي لوحدها. والشريحة اللي جنبه بتفتح إعادة تسمية الاتصال، مش اختياره.»
