# New Incoming Message

<!-- hand-added warning, keep it if this page is regenerated -->
> ⚠️ إرسال فردي: رقم واحد ورسالة واحدة. ممنوع تستخدمها لقايمة مستلمين، لأنها بتبعت ورا بعضها من غير فواصل. للإرسال الجماعي استخدم نود الحملات.
>
> ⚠️ Single send only: one recipient, one message. Do not use with a recipient list, sends fire back to back with no spacing. Use the campaign action for bulk sends.


- key: `new_incoming_message`
- type: trigger ()
- version: V1

## What it does

Fires once for every WhatsApp message that arrives on a device in the account, with the message text, sender and message id. Example: a customer writes to the shop number, the flow saves the message to a sheet or answers with Send Text Message. The webhook body is {body: {event, instance_id, message, phone, timestamp}, headers, query, requestType, url, attachment}: body.phone is your own device number, while the person who wrote in is body.message.sender_jid, a linked ID such as 211883739074807@lid that is not a phone number, with body.message.sender_name as their WhatsApp name. The text is body.message.content, the id is body.message.id, and body.message.type says text, image, video, audio or document with media_url for the file. Use body.message.id as the duplicate guard: Whats360 sends no signature or secret, so the body is data, not proof of origin.

يعمل مرة لكل رسالة واردة على جهاز في الحساب. phone هو رقم جهازك، والمرسل هو sender_jid وهو معرّف مرتبط وليس رقم هاتف.

## Input fields

| field | label | type | required | help |
|---|---|---|---|---|
| `setup_guide` | None | help | no | <div style="font-family: Arial, sans-serif; line-height: 1.6;">   <p><strong>🔗 Webhook Setup Guide</strong></p>   <ol>     <li>In Whats360, open <strong>Webhooks</strong> from the left menu and click <strong>New</strong>.</li>     <li>Choose the <strong>Incoming message</strong> event, paste the <strong>Webhook URL</strong> shown above, and save.</li>     <li>Turn the webhook on with its <strong>Activate</strong> switch.</li>   </ol>   <p><strong>📤 What happens next?</strong></p>   <ul>     <li>Whats360 sends every new incoming WhatsApp message to this URL, and the flow runs once for each message.</li>   </ul> <p><strong>⚠️ What this webhook does not give you</strong></p><ul><li>Whats360's outgoing webhook carries <strong>no signature and no secret header</strong>, so this trigger cannot verify who sent the event. Treat the body as data, not as proof of origin.</li><li>Use <strong>message_id</strong> as the duplicate guard: the same event delivered twice carries the same id, so a filter on it stops a message being processed twice.</li></ul></div> |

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
