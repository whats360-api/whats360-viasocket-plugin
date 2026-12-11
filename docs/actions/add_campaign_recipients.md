# Add Campaign Recipients

- key: `add_campaign_recipients`
- type: action (CREATE / Add)
- version: V1

## What it does

Adds recipients to an existing campaign and returns {added, success}. Example: create the campaign, then add [{"phone":"201234567890","name":"Ahmed"}] before starting it. Recipients accepts a JSON array of objects with a phone field, or a plain list of numbers separated by commas, spaces or semicolons; every phone needs the country code without +. Campaign is the campaign id, not its name, and the campaign must belong to the same device. Adding recipients does not send; Start Campaign sends. Adding to a campaign that already ran adds more people to the same campaign.

يضيف مستقبلين إلى حملة قائمة ويعيد عدد من أُضيف. الإضافة لا ترسل شيئًا، الإرسال يبدأ بـ Start Campaign.

## Input fields

| field | label | type | required | help |
|---|---|---|---|---|
| `instance_id` | Device | dropdown | yes | Select the device the campaign runs on. |
| `campaign_id` | Campaign | dropdown | yes | Select the campaign. |
| `recipients` | Recipients | string | yes | Enter the recipients as a JSON array; phone is required. Example: [{"phone":"201234567890","name":"Ahmed"}] |

## Output fields

| path | type |
|---|---|
| `message` | str |
| `success` | bool |
