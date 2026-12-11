# List Campaigns

- key: `list_campaigns`
- type: action (GET / List All)
- version: V1

## What it does

Lists the WhatsApp campaigns of one device and returns data.count plus data.campaigns, each with id, name, status, total, sent, failed and skipped. Example: run it to find the campaign id before Get Campaign Status, or to report how many campaigns are still running. Device is the Whats360 device id, not the campaign. Optional Response Fields narrows the returned columns. This is a read: it changes nothing and sends nothing.

يسرد حملات واتساب لجهاز واحد مع الحالة وعدد المرسل والفاشل، ولا يرسل شيئًا.

## Input fields

| field | label | type | required | help |
|---|---|---|---|---|
| `instance_id` | Device | dropdown | yes | Select the device whose campaigns to list. |
| `response_fields` | Response Fields | multiselect | no | Select the fields to return. Leave empty to return every field. |

## Output fields

| path | type |
|---|---|
| `data.success` | bool |
| `data.campaigns[].id` | str |
| `data.campaigns[].name` | str |
| `data.campaigns[].sent` | int |
| `data.campaigns[].error` | str |
| `data.campaigns[].total` | int |
| `data.campaigns[].failed` | int |
| `data.campaigns[].status` | str |
| `data.campaigns[].skipped` | int |
| `data.campaigns[].user_id` | str |
| `data.campaigns[].timezone` | str |
| `data.campaigns[].media_url` | str |
| `data.campaigns[].variables` | str |
| `data.campaigns[].batch_size` | int |
| `data.campaigns[].created_at` | int |
| `data.campaigns[].exclusions` | str |
| `data.campaigns[].media_type` | str |
| `data.campaigns[].started_at` | int |
| `data.campaigns[].daily_limit` | int |
| `data.campaigns[].instance_id` | str |
| `data.campaigns[].completed_at` | int |
| `data.campaigns[].instance_ids` | str |
| `data.campaigns[].max_delay_ms` | int |
| `data.campaigns[].min_delay_ms` | int |
| `data.campaigns[].campaign_type` | str |
| `data.campaigns[].pending_count` | int |
| `data.campaigns[].save_to_inbox` | bool |
| `data.campaigns[].send_hour_end` | int |
| `data.campaigns[].batch_pause_max` | int |
| `data.campaigns[].batch_pause_min` | int |
| `data.campaigns[].message_content` | str |
| `data.campaigns[].send_hour_start` | int |
| `data.campaigns[].content_variants` | str |
| `data.campaigns[].rate_limit_global` | int |
| `data.campaigns[].rate_limit_per_device` | int |
| `message` | null |

## Limits / الحدود

<!-- hand-added section, keep it if this page is regenerated -->

**It lists one device's campaigns, and reads only.** Campaigns belong to a device, so a campaign created on another device does not appear here. The action changes nothing and sends nothing.
*How we know:* the published description states both.

**بيسرد حملات جهاز واحد، وقراءة بس.** الحملات تابعة لجهاز، فحملة اتعملت على جهاز تاني ما بتظهرش هنا. والأكشن ما بتغيّر وما بتبعتش حاجة.
*إزاي عرفنا:* الوصف المنشور بيقول الاتنين.

**The counters are campaign-level, not per message.** total, sent, failed and skipped count the campaign; the list never says which number got which message. Per-message ids come from the Outgoing Message Sent webhook.
*How we know:* the published response carries counters and no message list, while the outgoing webhook carries one message_id per message.

**العدادات على مستوى الحملة، مش لكل رسالة.** total وsent وfailed وskipped بيعدّوا الحملة؛ اللستة ما بتقولش أي رقم خد أي رسالة. ومعرّفات الرسايل الفردية بتيجي من ويب هوك Outgoing Message Sent.
*إزاي عرفنا:* الرد المنشور فيه عدادات ومفيش لستة رسايل، وويب هوك الرسائل الصادرة فيه `message_id` لكل رسالة.

**In the Connection field, click the connection itself, the one showing the key or the email.** That opens the list of every connection on this plug; pick one and save, and it is stored on that node only. The chip next to it opens a rename box for the connection, not the choice of connection.

«لاختيار الاتصال: في خانة الاتصال، دوس على الاتصال نفسه، اللي مكتوب فيه المفتاح أو الإيميل. ده بيفتح قائمة كل الاتصالات المسجلة على البلاجن، تختار واحد وتحفظ، والاتصال بيتثبت على النود دي لوحدها. والشريحة اللي جنبه بتفتح إعادة تسمية الاتصال، مش اختياره.»
