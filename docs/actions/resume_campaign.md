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
