# Chatbot

<!-- hand-added page. The row is published in the app; this page follows the live item, read on
2026-12-12. Keep it when the manifest is regenerated. -->

- key: `match_numbered_reply` (unchanged when the node was renamed, so existing links still work)
- name in the app: **Chatbot**
- type: action (CREATE / Send)
- version: V19 published (action `row41he6p0oy`, live version record `rowgwqhgyihw`, read from the
  API on 2026-12-12 at 18:07 EET)
- history: the row went live first as **Match Numbered Reply**, a matcher that sent nothing. It now
  sends replies and its name is Chatbot. The old matching description is kept at the end of this page
  as history, not as the page's subject.

## What it does

Answers a direct WhatsApp message from keyword rules. It reads the incoming text, finds the first rule
that matches, and sends that rule's reply: text, or a file with an optional caption. It can quote the
customer's message above the reply, and it carries a default guard that returns without sending when
the message is a group message or one the node's own device sent.

It runs on the Whats360 Webhook trigger and does nothing without it: no incoming message, no reply.

**بيرد على رسالة واتساب مباشرة بقواعد كلمات مفتاحية.** بيقرا نص الرسالة الواردة، بيلاقي أول قاعدة مطابقة، وبيبعت ردها:
نص، أو ملف مع تعليق اختياري. ويقدر يقتبس رسالة العميل فوق الرد، وفيه حارس افتراضي بيرجع من غير إرسال لو الرسالة جاية من
جروب أو من نفس الجهاز. بيشتغل على تريجر Whats360 Webhook بس.

## Fields / الحقول

| key | label | type | required | what it is |
|---|---|---|---|---|
| `instance_id` | الجهاز (Instance ID) / Device | dropdown | required | The Whats360 device that sends the reply. The list comes from the connection you picked. |
| `jid` | jid المحادثة / Chat jid | string | required | The chat to answer: map `chat_jid` from Whats360 Webhook. A direct chat, not a group. |
| `incoming_message` | الرسالة الواردة / Incoming message | string | required | The text the rules match against: map `content` from the trigger. |
| `keyword_replies` | الردود بالكلمات المفتاحية / Keyword replies | string | optional | One rule per line: keywords (English commas) \| match mode \| reply text \| optional reply type \| optional file URL. |
| `reply_type` | نوع الرد الافتراضي / Default reply type | dropdown | optional | Used when a rule names no type. |
| `reply_media_url` | رابط ملف الرد الافتراضي / Default reply file URL | string | optional | Used when a rule names no file URL. |
| `message` | النص أو التعليق / Text or caption | string | optional | A plain message sent when no rule matched. |
| `message_type` | نوع الرسالة / Message type | dropdown | optional | The type of that plain message. |
| `media_url` | رابط الملف / Media URL | string | optional | Required when the plain message is an image, video, audio or document. |
| `options_question` | سؤال القايمة / Question above the list | string | optional | Sends a question with a numbered list under it. |
| `options` | خيارات القايمة / Options | string | optional | One option per line. |
| `append_keywords` | قايمة الكلمات تحت الرسالة / Append keyword list | dropdown | optional | When yes, the keyword list is appended under the message text. |
| `contact_name` | اسم العميل / Contact name | string | optional | Fills `{name}` in the reply. |
| `contact_phone` | رقم العميل / Contact phone | string | optional | Fills `{phone}` in the reply. |
| `quote` | الاقتباس / Quote | string | optional | An optional quote of the customer's message. |
| `quote_reply` | اقتباس الرد / Quote the reply | dropdown | optional | On: the reply quotes the incoming message. Off: the reply goes out plain. Default yes. |
| `node_guide` | الدليل / Node guide | string | optional | The in-node guide: what the node does, the device list, the rule grammar and the traps. |
| `is_from_me` | is_from_me / From me | string | optional | Map the trigger's `is_from_me`. When true the node returns without sending, so the flow never answers its own outgoing messages. |
| `is_group` | is_group | string | optional | Map the trigger's `is_group`. A group message gets no reply from this node. |
| `source` | المصدر / Source | string | optional | The message source from the webhook. The node reads it from the body itself; mapping it is not required. |

## Behaviour

- **Rules, one per line.** Keywords separated by English commas, then the match mode, then the reply.
  The first rule that matches wins, so put the longer, more specific keywords above the shorter ones.
- **Reply types.** Text, or a file with a caption: image, document, audio or video. A rule can set its
  own type and file URL; the two default fields cover the rest.
- **Quoting.** `quote_reply` on means the reply quotes the incoming message; `quote` carries an
  explicit quote when you want to control it. This is a quote inside the text, not a WhatsApp reply
  that is linked to the original message: the Whats360 send endpoint has no reply parameter.
- **The guard.** `is_from_me` true means the message came from the node's own device, and the node
  returns without sending. `is_group` true means a group message, and the node does not answer it.
  Both are what keep a flow from answering itself in a loop.
- **Numbered options inside the node.** `options_question` and `options` send a question with a
  numbered list, and `append_keywords` adds the keyword list under the text. The matching itself is
  this node's keyword matching, so a numbered answer is matched like any other keyword.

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

## What it does not do

- It does not fire on its own: Whats360 Webhook receives the message, this node answers it.
- It does not answer group messages, by default.
- It stores nothing. Matching happens against the rules on the node, not against a question it sent
  earlier in another run.
- It cannot reply as a linked reply to the original message; the quote is text.

## History: the node as Match Numbered Reply

The row was first published as a pure matcher: it took the incoming text and a keyword map and
returned which option matched, so a flow could branch without a second trigger. It sent nothing and
stored nothing. That behaviour is now part of Chatbot, and the trigger that still exposes the match as
event data is [Numbered Option Reply](../triggers/numbered_option_reply.md), which adds `body.reply`
with `matched`, `option_label`, `option_index`, `match_mode` and `options_known`.
