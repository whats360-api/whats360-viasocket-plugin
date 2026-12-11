# Create Campaign

- key: `create_campaign`
- type: action (CREATE / Add)
- version: V1

## What it does

Creates a campaign on a device in draft state and returns the new campaign with its id. Example: create "November offers" with the message text, then Add Campaign Recipients and Start Campaign. Creating does not send anything: a campaign only sends after Start Campaign. Campaign Name is the label you will see in the dashboard, Message is the text body every recipient receives, and Campaign Type decides whether it is a text or a media campaign. Daily Limit, Minimum/Maximum Delay, Batch Size and Batch Pause control the pace; Send From/Until Hour keep sends inside a time window; Variables feed placeholders in the message.

ينشئ حملة جديدة بحالة مسودة ويعيد معرّفها. الإنشاء وحده لا يرسل أي رسالة، والإرسال يبدأ فقط بعد Start Campaign.

## Input fields

| field | label | type | required | help |
|---|---|---|---|---|
| `instance_id` | Device | dropdown | yes | Select the device that runs the campaign. |
| `name` | Campaign Name | string | yes | Enter a name for the campaign (August offers). |
| `message_content` | Message | string | yes | Enter the message text; {{name}} inserts the recipient's name (Hello {{name}}, our offers are live). |
| `campaign_type` | Campaign Type | dropdown | no | Select the campaign type. Leave empty to use the account default. |
| `daily_limit` | Daily Limit | number | no | Enter the maximum messages per day. Whats360's default is 500 and its maximum 1000. |
| `min_delay_ms` | Minimum Delay (ms) | number | no | Enter the shortest wait between two messages, in milliseconds. Default 3000. |
| `max_delay_ms` | Maximum Delay (ms) | number | no | Enter the longest wait between two messages, in milliseconds. Default 7000. |
| `batch_size` | Batch Size | number | no | Enter how many messages go in one batch, 1 to 50. Default 20. |
| `batch_pause_min` | Batch Pause | number | no | Enter the rest between batches. The Whats360 dashboard labels this value in seconds. |
| `send_hour_start` | Send From Hour | dropdown | no | Select the hour sending starts. Default 08:00. |
| `send_hour_end` | Send Until Hour | dropdown | no | Select the hour sending stops. Default 22:00. |
| `variables` | Variables | dictionary | no | Enter global variables available to every recipient (store: Whats360). Leave empty for none. |

## Output fields

| path | type |
|---|---|
| `message` | str |
| `success` | bool |

## Limits / الحدود

<!-- hand-added section, keep it if this page is regenerated -->

**Creating does not send anything.** A campaign is created in draft state and only sends after Start Campaign. Creating a campaign with the wrong message costs nothing; starting it does.
*How we know:* the published description says the campaign is created in draft, and the tested campaign lifecycle only moved counters after Start Campaign.

**الإنشاء ما بيبعتش حاجة.** الحملة بتتعمل مسودة وتبعت بعد Start Campaign بس. فلو الرسالة غلط، الإنشاء ما بيكلفش حاجة؛ التشغيل هو اللي بيكلف.
*إزاي عرفنا:* الوصف المنشور بيقول إن الحملة بتتعمل مسودة، ودورة حياة الحملة اللي اتجرّبت ما حرّكتش العدادات غير بعد Start Campaign.

**The pacing fields have defaults and ranges you should know before you trust them.** `min_delay_ms` defaults to 3000 and `max_delay_ms` to 7000, `batch_size` defaults to 20 and takes 1 to 50, `daily_limit` defaults to 500 and takes up to 1000, and allowed hours default to 08:00 until 22:00. The batch pause field exists as `batch_pause_min` and `batch_pause_max`, and Whats360 does not state its unit anywhere in its docs.
*How we know:* the defaults and ranges are the ones stored in the live field help, and the batch pause help says the unit is not confirmed.

**خانات التباعد ليها قيم افتراضية وحدود لازم تعرفها قبل ما تعتمد عليها.** `min_delay_ms` افتراضيًا 3000 و`max_delay_ms` 7000، و`batch_size` افتراضيًا 20 وبياخد من 1 لـ50، و`daily_limit` افتراضيًا 500 وحد أقصى 1000، وساعات الإرسال من 08:00 لـ22:00. وخانة وقفة الدفعات موجودة كـ`batch_pause_min` و`batch_pause_max`، وWhats360 ما بيذكرش وحدتها في أي مكان في التوثيق.
*إزاي عرفنا:* القيم والحدود هي اللي محفوظة في مساعدة الحقول الحقيقية، ومساعدة وقفة الدفعات بتقول إن الوحدة مش مؤكدة.

**There is no delay-before-first-message setting and no per-campaign timezone.** The first message goes out as soon as the campaign starts; the delays are between messages. Allowed hours are read in the account's timezone, not a timezone you set per campaign.
*How we know:* the live field list has no such field, and the hour fields are plain hours with no timezone field beside them.

**مفيش إعداد تأخير قبل أول رسالة، ومفيش توقيت زمني لكل حملة.** أول رسالة بتخرج بمجرد ما الحملة تبدأ؛ والتأخيرات بين الرسايل. وساعات الإرسال بتتقرا بتوقيت الحساب، مش بتوقيت بتظبطه لكل حملة.
*إزاي عرفنا:* قايمة الحقول الحقيقية ما فيهاش خانة زي دي، وخانات الساعات ساعات عادية وما فيهاش خانة توقيت جنبها.

**In the Connection field, click the connection itself, the one showing the key or the email.** That opens the list of every connection on this plug; pick one and save, and it is stored on that node only. The chip next to it opens a rename box for the connection, not the choice of connection.

«لاختيار الاتصال: في خانة الاتصال، دوس على الاتصال نفسه، اللي مكتوب فيه المفتاح أو الإيميل. ده بيفتح قائمة كل الاتصالات المسجلة على البلاجن، تختار واحد وتحفظ، والاتصال بيتثبت على النود دي لوحدها. والشريحة اللي جنبه بتفتح إعادة تسمية الاتصال، مش اختياره.»
