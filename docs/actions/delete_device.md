# Delete Device

- key: `delete_device`
- type: action (DELETE / Remove)
- version: V1

## What it does

Deletes a device and returns {message, success}. Example: remove a test device after checking it. Device is the device id, not the phone number. Deletion is permanent: the device disappears from the dashboard, its WhatsApp session ends, and its campaigns and chats are no longer reachable through the API; the id can be reused for a new device only as a fresh, disconnected device. Disconnect Device first when you only want to stop sending.

يحذف الجهاز نهائيًا من الحساب وينهي جلسته. لا يمكن التراجع.

## Input fields

| field | label | type | required | help |
|---|---|---|---|---|
| `instance_id` | Device | dropdown | yes | Select the device to delete. Deleting removes it from your Whats360 account permanently. |

## Output fields

| path | type |
|---|---|
| `message` | str |
| `success` | bool |
