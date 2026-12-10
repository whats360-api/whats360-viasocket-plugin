# Create Device

- key: `create_device`
- type: action (CREATE / Add)
- version: V1

## What it does

Creates a new Whats360 device and returns {instance: {id, name, status}, success}. Example: create device id store2 with name "Store 2 support", then Connect Device to get its QR. Device ID is a slug you choose, letters and digits, and it cannot be changed or reused after deletion; Device Name is the friendly label shown in the dashboard. A new device starts disconnected and cannot send until it is connected by QR scan. Creating a device uses a slot on the Whats360 subscription.

ينشئ جهاز Whats360 جديدًا ويعيد معرّفه. الجهاز يبدأ غير متصل ولا يرسل قبل ربطه بمسح QR.

## Input fields

| field | label | type | required | help |
|---|---|---|---|---|
| `device_id` | Device ID | string | yes | Enter a short ID for the new device, using letters, digits and dashes only, for example store-2. This ID is how other actions and flows refer to the device. |
| `device_name` | Device Name | string | no | Enter a name to recognise the device in the dashboard, for example Cairo store. Leave empty to use the device ID as the name. |

## Output fields

| path | type |
|---|---|
| `message` | str |
| `success` | bool |
