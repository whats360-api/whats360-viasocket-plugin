# Get Device Status

- key: `get_device_status`
- type: action (GET / Search)
- version: V1

## What it does

Reads one device and returns connected, logged_in, status, phone, push_name and name. Example: check it before sending so a flow can stop when the device is disconnected instead of failing at the send. Device is the Whats360 device id from List Devices (the device id your account lists in this account), not the phone number and not the chat recipient. Returns status disconnected, qr_pending or connected; qr_pending means the device still needs a QR scan. This is a read: it changes nothing.

يقرأ حالة جهاز واحد ويعيد هل هو متصل ومسجل الدخول، مع الاسم واسم العرض.

## Input fields

| field | label | type | required | help |
|---|---|---|---|---|
| `instance_id` | Device | dropdown | yes | Select the device to check. |

## Output fields

| path | type |
|---|---|
| `id` | str |
| `name` | str |
| `phone` | str |
| `status` | str |
| `success` | bool |
| `connected` | bool |
| `logged_in` | bool |
| `push_name` | str |
