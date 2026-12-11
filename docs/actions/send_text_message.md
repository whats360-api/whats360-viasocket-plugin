# Send Text Message

<!-- hand-added warning, keep it if this page is regenerated -->
> ⚠️ إرسال فردي: رقم واحد ورسالة واحدة. ممنوع تستخدمها لقايمة مستلمين، لأنها بتبعت ورا بعضها من غير فواصل. للإرسال الجماعي استخدم نود الحملات.
>
> ⚠️ Single send only: one recipient, one message. Do not use with a recipient list, sends fire back to back with no spacing. Use the campaign action for bulk sends.


- key: `send_text_message`
- type: action (CREATE / Send)
- version: V1

## What it does

Sends one WhatsApp text message from a Whats360 device to one chat and returns Whats360's envelope: message, success, and response with id, chat_jid, timestamp, type and sent_by_staff. Example: a WooCommerce order is paid, then send "Order #1234 is confirmed" to 201030741766@s.whatsapp.net. Recipient takes a phone number (201030741766) or a full JID (201030741766@s.whatsapp.net, a linked ID ending in @lid, or a group ending in @g.us); a plain number is converted to <number>@s.whatsapp.net. Message is the text body itself, not a template name or an ID. Device is the Whats360 device that sends, not the recipient. Fails with Whats360's own error when the device is not connected or WhatsApp rejects the send (HTTP 463).

يرسل رسالة واتساب نصية واحدة من جهاز Whats360 إلى محادثة واحدة ويعيد معرّف الرسالة وحالة الإرسال. المستقبل يقبل رقم هاتف أو معرّف JID كامل، والنص هو جسم الرسالة نفسه.

## Input fields

| field | label | type | required | help |
|---|---|---|---|---|
| `instance_id` | Device | dropdown | yes | Select the WhatsApp device that sends the message. |
| `jid` | Chat ID | string | yes | Enter the recipient's WhatsApp ID: country code and number, then @s.whatsapp.net (201234567890@s.whatsapp.net), or a group ID ending in @g.us. |
| `msg` | Message | string | yes | Enter the message text to send (Your order #1234 is confirmed). |

## Output fields

| path | type |
|---|---|
| `message` | str |
| `success` | bool |
