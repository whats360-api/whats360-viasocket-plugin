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

**In the Connection field, click the connection itself, the one showing the key or the email.** That opens the list of every connection on this plug; pick one and save, and it is stored on that node only. The chip next to it opens a rename box for the connection, not the choice of connection.

«لاختيار الاتصال: في خانة الاتصال، دوس على الاتصال نفسه، اللي مكتوب فيه المفتاح أو الإيميل. ده بيفتح قائمة كل الاتصالات المسجلة على البلاجن، تختار واحد وتحفظ، والاتصال بيتثبت على النود دي لوحدها. والشريحة اللي جنبه بتفتح إعادة تسمية الاتصال، مش اختياره.»
