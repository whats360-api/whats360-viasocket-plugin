# Resume Campaign

- key: `resume_campaign`
- type: action (UPDATE / Update)
- version: V1

## What it does

Resumes a paused campaign and returns {message, success} plus pending, the number of recipients still to send. Example: resume after a pause and check pending to know how many messages are left. Campaign is the campaign id, not the name. When nothing is pending the call still succeeds and answers "No pending recipients — campaign completed". Use Start Campaign for a draft campaign that never ran.

يكمل حملة موقوفة مؤقتًا ويعيد عدد المستقبلين المتبقين.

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

**Resuming a campaign with nothing pending still succeeds.** It answers "No pending recipients — campaign completed" with success, so a flow that resumes on a timer keeps running instead of failing at the end of a campaign.
*How we know:* the published description states it.

**إكمال حملة مفيش فيها حاجة معلقة بينجح برضه.** بيرد بـ«No pending recipients — campaign completed» مع success، فأي فلو بيكمّل على مؤقت بيفضل شغال بدل ما يفشل في آخر الحملة.
*إزاي عرفنا:* الوصف المنشور بيقول كده.

**Resume is not Start.** A draft campaign that never ran is started with Start Campaign; Resume Campaign is for a campaign that was paused. Using the wrong one leaves the campaign where it was.
*How we know:* the published descriptions separate the two states.

**الإكمال مش التشغيل.** الحملة المسودة اللي ما اشتغلتش بتتشغّل بـStart Campaign؛ وResume Campaign للحملة اللي اتوقفت مؤقتًا. واستخدام الغلط بيسيب الحملة زي ما هي.
*إزاي عرفنا:* الأوصاف المنشورة بتفصل بين الحالتين.

**The connection field shows two chips when the connection has a title.** The value chip opens the list of connections; the title chip opens a rename box.
*How we know:* seen in the builder: the title chip opened an inline rename box, and the value chip opened the connection list.

**خانة الاتصال بتعرض شريطين لما يكون للاتصال عنوان.** شريط القيمة بيفتح لستة الاتصالات، وشريط العنوان بيفتح مربع إعادة تسمية.
*إزاي عرفنا:* اتشاف في المحرر: شريط العنوان فتح مربع إعادة تسمية، وشريط القيمة فتح لستة الاتصالات.
