# Delete Campaign

- key: `delete_campaign`
- type: action (DELETE / Remove)
- version: V1

## What it does

Deletes a campaign and its recipient list and returns {message, success}. Example: remove a test campaign after its run. Campaign is the campaign id, not the name. Deletion is permanent: the campaign disappears from the dashboard and cannot be restored, and its counters are lost. Stop Campaign first when the campaign is still running. This does not delete any message already delivered.

يحذف الحملة وقائمة مستقبليها نهائيًا. لا يمكن التراجع، والحملة تختفي من لوحة التحكم.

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
