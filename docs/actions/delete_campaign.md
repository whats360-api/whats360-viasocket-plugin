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

**The connection field shows two chips when the connection has a title.** The value chip opens the list of connections; the title chip opens a rename box.
*How we know:* seen in the builder: the title chip opened an inline rename box, and the value chip opened the connection list.

**خانة الاتصال بتعرض شريطين لما يكون للاتصال عنوان.** شريط القيمة بيفتح لستة الاتصالات، وشريط العنوان بيفتح مربع إعادة تسمية.
*إزاي عرفنا:* اتشاف في المحرر: شريط العنوان فتح مربع إعادة تسمية، وشريط القيمة فتح لستة الاتصالات.
