Runs on the Whats360 Webhook trigger and does nothing without it.

شغّال على ترigger الويب هوك بتاع Whats360، ومن غيره مش بيعمل حاجة.

---

## What it does / بيعمل إيه

**EN** — Replies to a direct WhatsApp message with a keyword rule, from a Whats360 device
you choose. It is the Group Sender engine scoped to one-to-one chats: no group variables,
no mention handling, first matching rule wins.

**AR** — بيرد على رسالة واتساب مباشرة بقاعدة كلمات مفتاحية، من جهاز Whats360 تختاره. نفس
محرك نود جروب سندر بس على المحادثات المباشرة: من غير متغيرات جروبات، ومن غير mention، وأول
قاعدة بتطابق هي اللي بترد.

**EN** — The flow is two nodes: the Whats360 Webhook trigger and this node. No third node is needed,
and nothing is sent without an incoming message.

**AR** — الفلو نودين: تريجر Whats360 Webhook والنود دي. مش محتاج نود تالتة، ومفيش إرسال من غير
رسالة واردة.

## When to use it / امتى تستخدمه

**EN** — Inside a flow whose trigger is the Whats360 Webhook, on an incoming direct-chat
message. Point the webhook row at the flow and keep the row on رسالة واردة only.

**AR** — جوه flow الترigger بتاعه ويب هوك Whats360، على رسالة واردة في محادثة مباشرة. وجّه
صف الويب هوك على الـflow وخلي الصف على "رسالة واردة" بس.

## Inputs / الخانات

| Field | Required | What goes in it |
| --- | --- | --- |
| Using Connection | yes | The Whats360 account. Pick it first; the device comes from it. |
| Device (Instance ID) | yes | A dropdown, fed by `GET https://whats360.live/api/v1/instances` through the selected connection's token, so it lists only that connection's devices. Pick from the list. |
| Chat jid | yes | Map from the trigger: `body.message.chat_jid`. |
| Incoming message | yes | Map from the trigger: `body.message.content`. |
| Keyword replies | yes | One rule per line, see below. |
| Default reply type | no | `text` when empty. |
| Reply media url | no | Used when the default reply type is media. |
| Contact name | no | Fills `{name}`. |
| Contact phone | no | Fills `{phone}`. |
| Quote | no | Quoted text prepended to the reply. |
| Message / Message type / Media url / Options | no | Outgoing-reply controls carried over from the group engine. |
| Options question, Append keywords | no | Numbered options and the keyword list under the reply. |
| is_from_me | no | Guard field. Map the trigger's `is_from_me` here. When it is true the node returns without sending, so the flow never answers its own outgoing messages. |
| Node guide | no | The in-node help text. |

## Rules / القواعد

One rule per line / قاعدة في كل سطر:

```
keywords (comma separated) | match mode | reply | optional reply type | optional file URL
```

- Modes: `contains` (default), `word`, `equals`. Arabic forms `جزء`, `كلمة`, `يساوي` work too.
- Arabic normalisation: harakat, tatweel, alef variants, ya / alef maqsura, ta marbuta.
- Two-way matching, stop-word handling, 3-character minimum, first matching rule wins.
- Reply types: text, image, document, audio, video. Inferred from the file extension,
  overridable per rule.
- Placeholders: `{name}`, `{phone}`, `{message}`.

## Proven success path / طريقة النجاح المثبتة

**Exact setup**
1. Trigger: Whats360 Webhook on the device that receives the messages.
2. Chat jid: map `body.message.chat_jid` from the trigger into the node's jid field. Never type a number there.
3. Device: the same device that received the message, the one the webhook row points at.
4. One keyword rule at minimum, with its reply text.

**Values that worked**
- jid = `{{body.message.chat_jid}}`
- device = the device that received the message
- reply = plain text, no placeholders required

**Fields that break it**
- A typed number in the jid field: the literal is sent as the JID and the API answers `invalid jid`.
- `sender_jid` used as the recipient: it is a LID (`...@lid`), not a phone number.
- A device other than the one that received the message: the reply leaves from a different number, in a different thread.
- An empty jid: the node has nowhere to send and the run fails.

**Evidence**: confirmed in the 2026-12-12 test run; the flow `scri426dppHd` run at 15:27 shows the trigger event carrying `body.message.chat_jid` into the node and the reply going out from the receiving device. The rule that matters: the reply goes back to the conversation the message came from, from the device that received it.

**الإعداد الصح**: التريجر Whats360 Webhook على الجهاز اللي بيستقبل الرسايل. خانة jid بتاخد `body.message.chat_jid` من التريجر، وممنوع تكتب رقم بإيدك فيها. الجهاز هو نفسه الجهاز اللي استقبل الرسالة. والقاعدة فيها كلمة مفتاحية واحدة على الأقل ومعاها نص الرد.

**القيم اللي اشتغلت**: jid = `{{body.message.chat_jid}}`، والجهاز هو المستقبل، والرد نص عادي.

**حقول بتكسر النود**: رقم مكتوب بإيد في خانة jid (الـAPI بيرد `invalid jid`)؛ استخدام `sender_jid` كمستقبل (ده LID مش رقم)؛ جهاز مختلف عن اللي استقبل (الرد بيطلع من رقم تاني وفي محادثة تانية)؛ jid فاضي (مفيش مكان يتبعت له).

**الدليل**: مؤكد في تجربة 2026-12-12؛ تشغيل الفلو `scri426dppHd` الساعة 15:27 بيوري الحدث الوارد وهو بيدخل `body.message.chat_jid` على النود، والرد طالع من الجهاز اللي استقبل. القاعدة: الرد بيرجع على نفس المحادثة اللي جاية منها الرسالة، ومن نفس الجهاز اللي استقبلها.

## Output / الناتج

The Whats360 send response, including the message id.

## Device selection / اختيار الجهاز

The connection chooses the Whats360 account. The Device field is a dropdown that the
connection fills from `GET https://whats360.live/api/v1/instances` using that connection's
token, so it shows only the devices that belong to it. One connection in this account
returns three devices and another returns one; the list follows the connection, not the
flow.

Pick the connection first, then the device from the list it gives you. A device id from a
different connection is rejected with `instance not found` — the most common
misconfiguration on this node. Device ids are not always `device_xxx` in shape; an account
can have a device whose id is the account name itself.

الاتصال بيحدد حساب Whats360. خانة الجهاز قايمة منسدلة بيجيبها الاتصال من
`GET https://whats360.live/api/v1/instances` بالتوكن بتاعه، فبتوري أجهزة الاتصال ده بس.
اختار الاتصال الأول وبعدين الجهاز من القايمة اللي بيوريها. لو حطيت ID جهاز من اتصال تاني
هيرجع `instance not found`.

## Panel warning / تحذير في اللوحة

The node panel draws its fields from the block's saved `metaData`, while the flow at
runtime reads `used_variables`. They can disagree. If a node opens showing an empty Device
or empty keyword rules while the flow is working, pressing Save writes those empty values
over the working ones and the node stops replying. Check the values before you save; if a
field looks empty but the flow has been answering, do not save that node — reload the flow
first and confirm the fields are populated.

لو فتحت النود ولقيت خانة الجهاز فاضية أو القواعد فاضية والـflow شغال، متضغطش Save. اللوحة
بتقرا من `metaData` والـruntime بيقرا من `used_variables`، ولو اتحفظت القيم الفاضية النود
بيبطّل يرد.

## Common errors / أخطاء شائعة

| Error | What it means | Fix |
| --- | --- | --- |
| `instance not found` | The device id does not belong to the selected connection. | Pick the device from the dropdown of the connection that owns it. |
| 500, recipient has not opened a conversation with the device yet | The number is new to that device. | Send one message from that phone to the device number first, then retry. |
| `Chat jid is required` | The jid mapping resolved to empty. | Check the trigger payload and the mapping on the jid field. |
| `Device is required` | The device field is empty. | Fill it from the connection's own device list. |

## Example rule set

```
السعر, اسعار | كلمة | السعر في الرسالة اللي تحت
السلام عليكم | وعليكم السلام ورحمة الله وبركاته
شحن | كلمة | الشحن من 3 لـ 5 أيام، وده ملف التفاصيل | ملف | <url>
صورة | كلمة | صورة المنتج | صورة | <url>
استرجاع | كلمة | خلال 14 يوم من الاستلام | صوت | <url>
```

Placeholder URLs must be replaced with real ones before publishing the page.

## Not covered here

`Order Alert` has no device field and sends on the account's default device. It is not
documented as accepting a device, because it does not.
