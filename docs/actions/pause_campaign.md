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
