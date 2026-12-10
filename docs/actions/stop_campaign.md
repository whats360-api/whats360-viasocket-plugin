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
