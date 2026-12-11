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

**The connection field shows two chips when the connection has a title.** The value chip opens the list of connections; the title chip opens a rename box.
*How we know:* seen in the builder: the title chip opened an inline rename box, and the value chip opened the connection list.

**خانة الاتصال بتعرض شريطين لما يكون للاتصال عنوان.** شريط القيمة بيفتح لستة الاتصالات، وشريط العنوان بيفتح مربع إعادة تسمية.
*إزاي عرفنا:* اتشاف في المحرر: شريط العنوان فتح مربع إعادة تسمية، وشريط القيمة فتح لستة الاتصالات.
