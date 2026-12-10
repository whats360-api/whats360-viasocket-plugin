# Get Device QR Code

- key: `get_device_qr`
- type: action (GET / Search)
- version: V1

## What it does

Returns the QR code of one device as {qr, status, success}. Example: a flow that creates a device runs this, shows qr to the operator, and polls Get Device Status until status becomes connected. qr is null when the device is already connected, so a null value means nothing to scan, not an error. Device is the device id from List Devices. This is a read: it changes nothing and starts nothing.

يعيد رمز QR لجهاز واحد مع حالته، وqr يكون null عندما يكون الجهاز متصلًا بالفعل.

## Input fields

| field | label | type | required | help |
|---|---|---|---|---|
| `instance_id` | Device | dropdown | yes | Select the device to get the QR code for. |

## Output fields

| path | type |
|---|---|
| `qr` | null |
| `status` | str |
| `success` | bool |
