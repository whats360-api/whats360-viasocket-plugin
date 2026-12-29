# Subscription Ending

- key: `subscription_ending`
- type: trigger ()
- version: V1

## What it does

Fires when the Whats360 subscription is near or at its end, so a flow can warn the owner before sending stops. Example: on this event, send a WhatsApp message to the owner and create a task in the CRM. The payload uses the same envelope as the other webhooks; read body.event for the event name Whats360 sends and body.instance_id for the device concerned. This trigger carries no customer message, so do not map message fields here. Whats360 sends X-Webhook-Signature: sha256=<hex>, so verify the signature before trusting the body.

يعمل عند اقتراب انتهاء اشتراك Whats360 أو انتهائه، لإرسال تنبيه للمالك قبل توقف الإرسال.

## Input fields

| field | label | type | required | help |
|---|---|---|---|---|
| `setup_guide` | None | help | no | <div style="font-family: Arial, sans-serif; line-height: 1.6;">   <p><strong>🔗 Webhook Setup Guide</strong></p>   <ol>     <li>In Whats360, open <strong>Webhooks</strong> from the left menu and click <strong>New</strong>.</li>     <li>Choose the <strong>Subscription end</strong> event, paste the <strong>Webhook URL</strong> shown above, and save.</li>     <li>Turn the webhook on with its <strong>Activate</strong> switch.</li>   </ol>   <p><strong>📤 What happens next?</strong></p>   <ul>     <li>Whats360 sends the notice to this URL when the subscription is near or at its end.</li>   </ul> <p><strong>⚠️ What this webhook does not give you</strong></p><ul><li>Whats360's outgoing webhook carries <strong>X-Webhook-Signature: sha256=&lt;hex&gt;</strong>, an HMAC-SHA256 of the raw body keyed by the webhook Secret, so this trigger can verify who sent the event before trusting the body.</li><li>Use <strong>message_id</strong> as the duplicate guard: the same event delivered twice carries the same id, so a filter on it stops a message being processed twice.</li></ul></div> |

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
