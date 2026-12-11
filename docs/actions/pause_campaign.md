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

**The connection field shows two chips when the connection has a title.** The value chip opens the list of connections; the title chip opens a rename box.
*How we know:* seen in the builder: the title chip opened an inline rename box, and the value chip opened the connection list.

**خانة الاتصال بتعرض شريطين لما يكون للاتصال عنوان.** شريط القيمة بيفتح لستة الاتصالات، وشريط العنوان بيفتح مربع إعادة تسمية.
*إزاي عرفنا:* اتشاف في المحرر: شريط العنوان فتح مربع إعادة تسمية، وشريط القيمة فتح لستة الاتصالات.
