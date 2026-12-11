# New Incoming Message

<!-- hand-added warning, keep it if this page is regenerated -->
> ⚠️ إرسال فردي: رقم واحد ورسالة واحدة. ممنوع تستخدمها لقايمة مستلمين، لأنها بتبعت ورا بعضها من غير فواصل. للإرسال الجماعي استخدم نود الحملات.
>
> ⚠️ Single send only: one recipient, one message. Do not use with a recipient list, sends fire back to back with no spacing. Use the campaign action for bulk sends.


- key: `new_incoming_message`
- type: trigger ()
- version: V1

## What it does

Fires once for every WhatsApp message that arrives on a device in the account, with the message text, sender and message id. Example: a customer writes to the shop number, the flow saves the message to a sheet or answers with Send Text Message. The webhook body is {body: {event, instance_id, message, phone, timestamp}, headers, query, requestType, url, attachment}: body.phone is your own device number, while the person who wrote in is body.message.sender_jid, a linked ID such as <lid>@lid that is not a phone number, with body.message.sender_name as their WhatsApp name. The text is body.message.content, the id is body.message.id, and body.message.type says text, image, video, audio or document with media_url for the file. Use body.message.id as the duplicate guard: Whats360 sends no signature or secret, so the body is data, not proof of origin.

يعمل مرة لكل رسالة واردة على جهاز في الحساب. phone هو رقم جهازك، والمرسل هو sender_jid وهو معرّف مرتبط وليس رقم هاتف.

## Limits and traps / الحدود والمصايد

<!-- hand-added section, keep it if this page is regenerated -->

**The payload carries `chat_jid`, and that is what a send action needs as its recipient.** Map it instead of typing a number: Actions → New Incoming Message → message → chat_jid.
*How we know:* `chat_jid` is on this trigger's output list, and the send actions accept a number or a full JID in their recipient field.

**`sender_name` can come back empty.** It is the sender's WhatsApp display name, and a contact who never set one sends nothing here.
*How we know:* a live incoming event carried an empty `sender_name` for a sender with no saved name.

**`sender_jid` is a LID and cannot be used as a recipient.** It is a linked identifier, not a phone number, so it does not deliver: the send actions need a number or a JID Whats360 can address.
*How we know:* live events carried `sender_jid` as a `<number>@lid` value, and the send actions take a phone number or a full JID such as `<number>@s.whatsapp.net`.

**`chat_jid` في الـpayload هو اللي أكشن الإرسال محتاجه كمستقبل.** اربطه بدل ما تكتب رقم بإيدك: Actions → New Incoming Message → message → chat_jid.
*إزاي عرفنا:* `chat_jid` موجود في حقول التريجر، وأكشنات الإرسال بتقبل رقم أو JID كامل في خانة المستقبل.

**`sender_name` ممكن يرجع فاضي.** هو اسم المرسل على واتساب، واللي ماعملش اسم مش بيبعت حاجة هنا.
*إزاي عرفنا:* حدث وارد حقيقي رجّع `sender_name` فاضي لمرسل ماعندهوش اسم محفوظ.

**`sender_jid` معرّف LID وما ينفعش يبقى مستقبل.** هو معرّف مرتبط وليس رقم هاتف، فمش بيوصّل: أكشنات الإرسال محتاجة رقم أو JID يقدر Whats360 يوصّله.
*إزاي عرفنا:* أحداث حقيقية رجّعت `sender_jid` بقيمة `<number>@lid`، وأكشنات الإرسال بتاخد رقم هاتف أو JID كامل زي `<number>@s.whatsapp.net`.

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
