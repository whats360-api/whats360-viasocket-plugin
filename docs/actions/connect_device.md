# Connect Device

- key: `connect_device`
- type: action (UPDATE / Update)
- version: V1

## What it does

Starts the connection of a device and returns {qr, phone, status, success}. Example: run it on a new device, then poll Get Device Status until status is connected. Device is the device id, not the phone number. The answer is usually status qr_pending with an empty qr, and the QR itself comes from Get Device QR Code or the dashboard; a device that is already connected answers without a QR. Connecting does not send any message.

يبدأ ربط الجهاز ويعيد حالته. عادة تكون qr_pending ويُقرأ رمز QR من Get Device QR Code أو من لوحة التحكم.

## Input fields

| field | label | type | required | help |
|---|---|---|---|---|
| `instance_id` | Device | dropdown | yes | Select the device to connect. It must be a device in your Whats360 account. |

## Output fields

| path | type |
|---|---|
| `message` | str |
| `success` | bool |
