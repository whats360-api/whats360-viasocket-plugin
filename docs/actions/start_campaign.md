# Start Campaign

- key: `start_campaign`
- type: action (UPDATE / Update)
- version: V1

## What it does

Starts a campaign and returns {message, success}. Example: after the campaign has recipients, run this and then poll Get Campaign Status until it completes. Campaign is the campaign id from Create Campaign, not the campaign name. A campaign with no recipients fails with "Campaign has no recipients", so add recipients first. Starting a paused campaign is the same call as starting a draft one; use Resume Campaign for a paused campaign you want to continue. This is the action that actually sends messages to every recipient in the campaign.

يرسل كل مستقبلي الحملة ويبدأ التنفيذ. لا يعمل إذا لم يكن للحملة مستقبلون.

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
