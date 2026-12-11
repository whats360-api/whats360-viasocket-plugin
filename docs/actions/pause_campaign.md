# Pause Campaign

- key: `pause_campaign`
- type: action (UPDATE / Update)
- version: V1

## What it does

Pauses a running campaign and returns {message, success}. Example: pause a campaign when a stock item runs out, then Resume Campaign when it is back. Campaign is the campaign id, not the name. Pausing keeps the recipients that were not sent yet, so nothing is lost; Stop Campaign is the call that discards the rest. Returns success false with Whats360's message when the campaign is not in a state that can be paused.

يوقف حملة جارية مؤقتًا ويحفظ بقية المستقبلين لاستكمالهم لاحقًا.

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

**Pausing keeps the recipients that were not sent yet.** Nothing is lost by a pause: Resume Campaign continues from where it stopped and returns how many are still pending. Stop Campaign is the call that discards the rest.
*How we know:* the published description states it, and Resume Campaign returns a pending count.

**الإيقاف المؤقت بيحفظ المستقبلين اللي ما اتبعتلهمش.** الإيقاف المؤقت ما بيضيّعش حاجة: Resume Campaign بيكمل من حيث وقف وبيرجّع عدد المتبقي. أما Stop Campaign فهو اللي بيرمي الباقي.
*إزاي عرفنا:* الوصف المنشور بيقول كده، وResume Campaign بيرجّع عدد المتبقي.

**Pausing a campaign that is not running fails without changing anything.** The action returns success false with Whats360's own message when the campaign is not in a state that can be paused, so a flow should branch on success instead of assuming the pause happened.
*How we know:* the published description states it.

**إيقاف حملة مش شغالة بيفشل من غير ما يغيّر حاجة.** الأكشن بترجّع success false مع رسالة Whats360 نفسها لما الحملة ما تكونش في حالة تسمح بالإيقاف، فالفلو لازم يفرّع على success بدل ما يفترض إن الإيقاف حصل.
*إزاي عرفنا:* الوصف المنشور بيقول كده.

**In the Connection field, click the connection itself, the one showing the key or the email.** That opens the list of every connection on this plug; pick one and save, and it is stored on that node only. The chip next to it opens a rename box for the connection, not the choice of connection.

«لاختيار الاتصال: في خانة الاتصال، دوس على الاتصال نفسه، اللي مكتوب فيه المفتاح أو الإيميل. ده بيفتح قائمة كل الاتصالات المسجلة على البلاجن، تختار واحد وتحفظ، والاتصال بيتثبت على النود دي لوحدها. والشريحة اللي جنبه بتفتح إعادة تسمية الاتصال، مش اختياره.»
