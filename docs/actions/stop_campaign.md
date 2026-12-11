# Stop Campaign

- key: `stop_campaign`
- type: action (UPDATE / Update)
- version: V1

## What it does

Stops a campaign for good and returns {message, success}. Example: stop a campaign that was created with the wrong message before it reaches everyone. Campaign is the campaign id, not the name. Stopping discards the recipients that were not sent yet and cannot be undone: to continue later you would create a new campaign. Use Pause Campaign when the stop is temporary. The campaign stays in the dashboard with status cancelled until you delete it.

يوقف الحملة نهائيًا ويلغي بقية المستقبلين. لا يمكن استكمالها بعد ذلك، استخدم Pause للإيقاف المؤقت.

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

**Stopping is final and discards the rest.** Recipients that were not sent yet are discarded and cannot be continued: to reach them you create a new campaign. The campaign stays in the dashboard as cancelled until you delete it.
*How we know:* the published description states it.

**الإيقاف النهائي ما بيترجعش وبيرمي الباقي.** المستقبلين اللي ما اتبعتلهمش بيترموا وما ينفعش تكملهم: علشان توصلهم بتعمل حملة جديدة. والحملة بتفضل في لوحة التحكم بحالة cancelled لحد ما تحذفها.
*إزاي عرفنا:* الوصف المنشور بيقول كده.

**Stop is not Pause.** Use Pause Campaign when the stop is temporary; Stop throws away the remainder, which is the one irreversible choice in the campaign set.
*How we know:* the published descriptions of Stop and Pause state the difference.

**الإيقاف النهائي مش الإيقاف المؤقت.** استخدم Pause Campaign لو التوقف مؤقت؛ أما Stop فبيرمي الباقي، وده الاختيار الوحيد اللي ما يترجعش في مجموعة الحملات.
*إزاي عرفنا:* أوصاف Stop وPause المنشورة بتوضح الفرق.

**In the Connection field, click the connection itself, the one showing the key or the email.** That opens the list of every connection on this plug; pick one and save, and it is stored on that node only. The chip next to it opens a rename box for the connection, not the choice of connection.

«لاختيار الاتصال: في خانة الاتصال، دوس على الاتصال نفسه، اللي مكتوب فيه المفتاح أو الإيميل. ده بيفتح قائمة كل الاتصالات المسجلة على البلاجن، تختار واحد وتحفظ، والاتصال بيتثبت على النود دي لوحدها. والشريحة اللي جنبه بتفتح إعادة تسمية الاتصال، مش اختياره.»
