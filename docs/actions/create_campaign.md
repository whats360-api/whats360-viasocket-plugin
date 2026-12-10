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
