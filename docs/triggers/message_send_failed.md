# Message Send Failed

- key: `message_send_failed`
- type: trigger ()
- version: V1

## What it does

Fires when Whats360 cannot deliver a message from a device, with the same webhook envelope as the other message triggers. Example: alert the support team when an order confirmation fails, then retry with Send Text Message. Read body.message.id and body.message.chat_jid to know which message and which chat failed, and body.event for the event name Whats360 sends for this webhook. Treat it as a signal to check, not as proof the message never arrived: delivery can fail silently on the recipient side after WhatsApp accepted it. Use body.message.id as the duplicate guard, since Whats360 sends no signature.

يعمل عندما يفشل توصيل رسالة من جهاز. يعيد نفس هيكل باقي التنبيهات، ويستخدم message.id كحارس للتكرار.

## Input fields

| field | label | type | required | help |
|---|---|---|---|---|
| `setup_guide` | None | help | no | <div style="font-family: Arial, sans-serif; line-height: 1.6;">   <p><strong>🔗 Webhook Setup Guide</strong></p>   <ol>     <li>In Whats360, open <strong>Webhooks</strong> from the left menu and click <strong>New</strong>.</li>     <li>Choose the <strong>Send failure</strong> event, paste the <strong>Webhook URL</strong> shown above, and save.</li>     <li>Turn the webhook on with its <strong>Activate</strong> switch.</li>   </ol>   <p><strong>📤 What happens next?</strong></p>   <ul>     <li>Whats360 sends every failed send to this URL, and the flow runs once for each failure.</li>   </ul> <p><strong>⚠️ What this webhook does not give you</strong></p><ul><li>Whats360's outgoing webhook carries <strong>no signature and no secret header</strong>, so this trigger cannot verify who sent the event. Treat the body as data, not as proof of origin.</li><li>Use <strong>message_id</strong> as the duplicate guard: the same event delivered twice carries the same id, so a filter on it stops a message being processed twice.</li></ul></div> |

## Output fields

| path | type |
|---|---|
| `phone` | str |
| `message` | str |
| `chat_jid` | str |
| `media_url` | str |
| `timestamp` | str |
| `message_id` | str |
| `instance_id` | str |
| `sender_name` | str |
| `viasocket_help` | str |
