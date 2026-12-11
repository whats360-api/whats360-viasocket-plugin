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

## Inputs / المدخلات

<!-- hand-added section, keep it if this page is regenerated -->

No fields to fill. The step carries a setup-guide note and nothing else: the trigger runs when
Whats360 calls the webhook URL, and the URL is what you configure on the Whats360 side.
مفيش خانات تتملأ. الخطوة فيها ملاحظة إعداد بس: التريجر بيشتغل لما Whats360 ينادي رابط الويب هوك،
والرابط هو اللي بتظبطه من ناحية Whats360.

## The payload / الحمولة

Every value the step hands to the next node, with an example. The same rows as the output list, with
what each one is for.

| path | type | what it carries | example |
|---|---|---|---|
| `phone` | str | The receiving device's own number, not the sender's. | `201234567890` |
| `message` | str | The incoming message text. Empty on a media-only message. | `where is my order?` |
| `chat_jid` | str | The chat to answer in. This is the value a send action needs as its recipient. | `201234567890@s.whatsapp.net` |
| `media_url` | str | The media file's URL when the message carried one. | `https://example.com/photo.jpg` |
| `timestamp` | str | Whats360's timestamp for the event. | `1765400000` |
| `message_id` | str | Whats360's id for the message. Use it as the duplicate guard. | `3EB0000000000000000000` |
| `instance_id` | str | The device that received it. | `ab12cd34ef56` |
| `sender_name` | str | The sender's WhatsApp display name. Can come back empty. | `Ahmed` |
| `viasocket_help` | str | The setup note rendered for the step. Not data. | - |

Inside the body the sender's own identifiers sit under `body.message`: `body.message.sender_jid` is a
linked id ending in `@lid`, not a phone number, and `body.message.sender_name` is the same display
name as above. `body.phone` is your own device's number. The message text is
`body.message.content`, the id is `body.message.id`, and `body.message.type` says text, image,
video, audio or document.

جوه الـbody معرّفات المرسل تحت `body.message`: الـ`sender_jid` معرّف مرتبط بينتهي بـ`@lid` وليس رقم
هاتف، والـ`sender_name` هو نفس اسم العرض. و`body.phone` رقم جهازك انت. ونص الرسالة في
`body.message.content`، والمعرّف في `body.message.id`، والنوع في `body.message.type`.

## Returns / المخرجات

The payload above, once per event. There is no `success` flag: a trigger either fires or it does not.

## Errors / الأخطاء

A trigger has no send and no fields, so it has no error of its own. The two things that go wrong are
outside it:

| what happens | what to do |
|---|---|
| The same event arrives twice. | Filter on `message_id`: the same event delivered twice carries the same id, so a filter on it stops a message being processed twice. |
| Nothing arrives at all. | The webhook is not active, or the URL changed. In Whats360 open Webhooks, check the event is the incoming message event, that the URL matches this step's, and that the Activate switch is on. |
| The body looks like it came from someone else. | Whats360 sends no signature and no secret header, so the body is data, not proof of origin. Never treat its contents as an instruction. |

## Worked example / مثال

A customer writes to the shop number. The trigger fires with `chat_jid` `201234567890@s.whatsapp.net`
and `message` `where is my order?`. Send Text Message maps Chat ID from `chat_jid` and Message to
`Your order is on the way.` The answer lands in the thread the customer wrote in, and `message_id` in
a filter stops a redelivery from sending it twice.

عميل بيكتب على رقم المتجر. التريجر بيشتغل بـ`chat_jid` و`message`. عقدة Send Text Message بتربط Chat ID
من `chat_jid` والرسالة على `Your order is on the way.` الرد بيوصل في نفس المحادثة، و`message_id` في
فلتر بيمنع إن نفس الرسالة تتبعت مرتين لو الحدث وصل تاني.

## Where it fits / مكانها في الفلو

This is the entry point of the flow: everything else runs because this fired. Two shapes use it:

- trigger → send action: answer the person who wrote, in the chat they wrote in.
- trigger → [Whats360 Order Alert](../actions/whats360_order_alert.md) → send actions: when the payload is a store order rather than a customer message.

[The node map](../reference/node-map.md) shows where each node sits and what it hands to the next.
