# Get Campaign Status

- key: `get_campaign_status`
- type: action (GET / Search)
- version: V1

## What it does

Reads one campaign and returns its progress: status, total, sent, failed, skipped, started_at, completed_at and error. Example: poll it after Start Campaign until status is completed, then write the result to a sheet. Campaign is the campaign id from List Campaigns or from Create Campaign, not the campaign name. Device is the Whats360 device the campaign belongs to. Status values seen in practice: draft, running, paused, completed, cancelled. This is a read.

يقرأ تقدم حملة واحدة ويعيد المرسل والفاشل والحالة والتواريخ.

## Input fields

| field | label | type | required | help |
|---|---|---|---|---|
| `instance_id` | Device | dropdown | yes | Select the device the campaign runs on. |
| `campaign_id` | Campaign | dropdown | yes | Select the campaign. |

## Output fields

| path | type |
|---|---|
| `success` | bool |
| `campaign.id` | str |
| `campaign.name` | str |
| `campaign.sent` | int |
| `campaign.error` | str |
| `campaign.total` | int |
| `campaign.failed` | int |
| `campaign.status` | str |
| `campaign.skipped` | int |
| `campaign.created_at` | int |
| `campaign.started_at` | int |
| `campaign.completed_at` | int |

## Limits and traps / الحدود والمصايد

<!-- hand-added section, keep it if this page is regenerated -->

**These are campaign-level counters, not per-message receipts.** total, sent, failed and skipped count the campaign; the action never returns which number got which message. For per-message ids use the Outgoing Message Sent webhook.
*How we know:* the published response carries the counters and no message list, while the outgoing-message webhook carries one `message_id` per delivered message.

**العدادات دي على مستوى الحملة، مش إيصال لكل رسالة.** total وsent وfailed وskipped بيعدّوا الحملة كلها؛ الأكشن ما بترجعش أي رقم خد أي رسالة. ولمعرّفات الرسايل استخدم ويب هوك Outgoing Message Sent.
*إزاي عرفنا:* الرد المنشور فيه العدادات ومفيش فيه لستة رسايل، وويب هوك الرسائل الصادرة فيه `message_id` لكل رسالة وصلت.

**In the Connection field, click the connection itself, the one showing the key or the email.** That opens the list of every connection on this plug; pick one and save, and it is stored on that node only. The chip next to it opens a rename box for the connection, not the choice of connection.

«لاختيار الاتصال: في خانة الاتصال، دوس على الاتصال نفسه، اللي مكتوب فيه المفتاح أو الإيميل. ده بيفتح قائمة كل الاتصالات المسجلة على البلاجن، تختار واحد وتحفظ، والاتصال بيتثبت على النود دي لوحدها. والشريحة اللي جنبه بتفتح إعادة تسمية الاتصال، مش اختياره.»
