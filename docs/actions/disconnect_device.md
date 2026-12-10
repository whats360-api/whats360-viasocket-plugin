# Disconnect Device

- key: `disconnect_device`
- type: action (UPDATE / Update)
- version: V1

## What it does

Disconnects a device from WhatsApp and returns {message, success}. Example: disconnect a device that is being moved to another phone. Device is the device id, not the phone number. Disconnecting logs the WhatsApp session out but keeps the device and its campaigns in the account, so it can be connected again later with a new QR scan. While disconnected, every send action on that device fails. Use Delete Device to remove it entirely.

يفصل الجهاز عن واتساب ويبقي عليه في الحساب. أي إرسال من الجهاز يفشل وهو مفصول.

## Input fields

| field | label | type | required | help |
|---|---|---|---|---|
| `instance_id` | Device | dropdown | yes | Select the device to disconnect. It stays in your Whats360 account and can be connected again later. |

## Output fields

| path | type |
|---|---|
| `message` | str |
| `success` | bool |
