# Delete Campaign

- key: `delete_campaign`
- type: action (DELETE / Remove)
- version: V1

## What it does

Deletes a campaign and its recipient list and returns {message, success}. Example: remove a test campaign after its run. Campaign is the campaign id, not the name. Deletion is permanent: the campaign disappears from the dashboard and cannot be restored, and its counters are lost. Stop Campaign first when the campaign is still running. This does not delete any message already delivered.

يحذف الحملة وقائمة مستقبليها نهائيًا. لا يمكن التراجع، والحملة تختفي من لوحة التحكم.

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

## Limits / الحدود

<!-- hand-added section, keep it if this page is regenerated -->

**Deletion is permanent and takes the counters with it.** The campaign disappears from the dashboard and cannot be restored; its counters are lost. Messages already delivered are not affected.
*How we know:* the published description states it.

**الحذف نهائي وبياخد العدادات معاه.** الحملة بتختفي من لوحة التحكم وما ينفعش ترجع، وعداداتها بتضيع. والرسايل اللي اتسلّمت خلاص ما بتتأثرش.
*إزاي عرفنا:* الوصف المنشور بيقول كده.

**Stop a running campaign before deleting it.** Deleting a campaign that is still running leaves the send in an unknown state; Stop Campaign first, then delete.
*How we know:* the published description says to stop first when the campaign is still running.

**أوقف الحملة قبل ما تحذفها.** حذف حملة شغالة بيسيب الإرسال في حالة غير معروفة؛ أوقفها بـStop Campaign الأول وبعدها احذف.
*إزاي عرفنا:* الوصف المنشور بيقول أوقفها الأول لو لسه شغالة.

**In the Connection field, click the connection itself, the one showing the key or the email.** That opens the list of every connection on this plug; pick one and save, and it is stored on that node only. The chip next to it opens a rename box for the connection, not the choice of connection.

«لاختيار الاتصال: في خانة الاتصال، دوس على الاتصال نفسه، اللي مكتوب فيه المفتاح أو الإيميل. ده بيفتح قائمة كل الاتصالات المسجلة على البلاجن، تختار واحد وتحفظ، والاتصال بيتثبت على النود دي لوحدها. والشريحة اللي جنبه بتفتح إعادة تسمية الاتصال، مش اختياره.»
