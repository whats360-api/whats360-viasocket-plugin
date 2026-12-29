# Outgoing Message Sent

- key: `outgoing_message_sent`
- type: trigger ()
- version: V1

## What it does

Fires once for every message Whats360 sends from a device, whether it came from a flow action, the dashboard or the API. Example: log every outgoing reply to a CRM, or count daily sends. The body has the same envelope as the incoming trigger, with body.event message_outgoing, body.message.is_from_me true, body.message.source api:v1 when it came from the API, and body.message.sender_jid like 201030741766:1@s.whatsapp.net. body.phone is the device number, body.message.chat_jid is the chat the message went to, and body.message.content is the text. Beware loops: a flow that sends on this trigger will see its own send and can trigger itself again, so filter on body.message.source or on the sender.

يعمل مرة لكل رسالة يرسلها Whats360 من أي جهاز. احترس من الحلقات: إرسال من داخل نفس الـflow سيظهر هنا ويستطيع تشغيله مرة أخرى.

## Input fields

| field | label | type | required | help |
|---|---|---|---|---|
| `setup_guide` | None | help | no | <div style="font-family: Arial, sans-serif; line-height: 1.6;">   <p><strong>🔗 Webhook Setup Guide</strong></p>   <ol>     <li>In Whats360, open <strong>Webhooks</strong> from the left menu and click <strong>New</strong>.</li>     <li>Choose the <strong>Outgoing message</strong> event, paste the <strong>Webhook URL</strong> shown above, and save.</li>     <li>Turn the webhook on with its <strong>Activate</strong> switch.</li>   </ol>   <p><strong>📤 What happens next?</strong></p>   <ul>     <li>Whats360 sends every message it sends out to this URL, and the flow runs once for each one.</li>   </ul> <p><strong>⚠️ What this webhook does not give you</strong></p><ul><li>Whats360's outgoing webhook carries <strong>X-Webhook-Signature: sha256=&lt;hex&gt;</strong>, an HMAC-SHA256 of the raw body keyed by the webhook Secret, so this trigger can verify who sent the event before trusting the body.</li><li>Use <strong>message_id</strong> as the duplicate guard: the same event delivered twice carries the same id, so a filter on it stops a message being processed twice.</li></ul></div> |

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
