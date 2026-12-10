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
