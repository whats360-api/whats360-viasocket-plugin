# List Devices

- key: `list_devices`
- type: action (GET / List All)
- version: V1

## What it does

Lists every Whats360 device in the account and returns data.count plus data.instances, each with id, name, phone, status, auto_connect and unread counts. Example: run it once at the start of a flow to get the device id, then pass that id to Send Text Message instead of hardcoding it. This is a read: it changes nothing and sends nothing. Optional Response Fields narrows the returned columns; leave it empty to get all of them. Use Get Device Status when you already know the device id and need only its connection state.

يسرد كل أجهزة Whats360 في الحساب مع المعرّف والاسم والرقم والحالة، ولا يغير أي شيء.

## Input fields

| field | label | type | required | help |
|---|---|---|---|---|
| `response_fields` | Response Fields | multiselect | no | Select the fields to return. Leave empty to return every field. |

## Output fields

| path | type |
|---|---|
| `data.count` | int |
| `data.success` | bool |
| `data.instances[].id` | str |
| `data.instances[].name` | str |
| `data.instances[].phone` | str |
| `data.instances[].status` | str |
| `data.instances[].channel` | str |
| `data.instances[].created_at` | int |
| `data.instances[].unread_msgs` | int |
| `data.instances[].auto_connect` | bool |
| `data.instances[].unread_chats` | int |
| `message` | null |
