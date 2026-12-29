# Whats360 Webhook

<!-- hand-added warning, keep it if this page is regenerated -->
> ⚠️ إرسال فردي: رقم واحد ورسالة واحدة. ممنوع تستخدمها لقايمة مستلمين، لأنها بتبعت ورا بعضها من غير فواصل. للإرسال الجماعي استخدم نود الحملات.
>
> ⚠️ Single send only: one recipient, one message. Do not use with a recipient list, sends fire back to back with no spacing. Use the campaign action for bulk sends.

- name: **Whats360 Webhook**
- key: `new_incoming_message`
- type: trigger
- version: V1

The node's on-screen name is **Whats360 Webhook**. The key `new_incoming_message` is the stable
identifier and does not change; the file keeps that name so existing links still work.

## What it does

This node is a **webhook receiver**. It makes its own webhook URL when you add it to a flow, and it
fires every time Whats360 posts an event to that URL.

It holds **no connection, no device and no account field**, and it asks for no key or token. Nothing
on the node picks an account. The account is picked on the **Whats360 side**, by the webhook row you
create there that posts to this URL. So a person who wants to choose an account in a dropdown cannot
do it here: the dropdown does not exist, and the setup below is where the account gets chosen.

What it hands the flow: the message text, the chat to answer in, the sender's WhatsApp name, the
provider message id and the media URL. Field by field in [The payload](#the-payload--الحمولة).

النود دي **مستقبِل ويب هوك**: بتعمل رابط ويب هوك بتاعها لما تضيفها للفلو، وبتشتغل كل مرة Whats360 يبعت
حدث على الرابط ده.

مفيش فيها **كونكشن ولا جهاز ولا خانة حساب**، ومش بتطلب مفتاح ولا توكن. مفيش حاجة في النود بتختار
الحساب. الحساب بيتحدد من **ناحية Whats360**، من صف الويب هوك اللي بتعمله هناك وبيبعت على الرابط ده.
يعني اللي عايز يختار الحساب من قايمة منسدلة مش هيلاقيها هنا: الخانة مش موجودة، والخطوات اللي تحت هي
مكان اختيار الحساب.

## Setup: the required manual step / خطوات الإعداد (إجباري)

**The node generates its URL on its own. You then paste that URL into your Whats360 account.** There
is no automatic link between ViaSocket and Whats360, no API call that creates this row, and no
endpoint on the Whats360 side that can be added to make it automatic. So this step is **required**,
and it is done by hand, in this order. Do not skip it: until the row exists and is on, the flow never
fires.

**النود بتعمل الرابط بتاعها لوحدها. انت بعدها بتنقل الرابط ده على حسابك في Whats360.** مفيش ربط
تلقائي بين ViaSocket وWhats360، ومفيش API بيعمل الصف ده، ومفيش endpoint ينضاف على ناحية Whats360
يخليه تلقائي. فالخطوة دي **إجبارية** وبتتعمل بالإيد، بالترتيب ده. متتخطاهاش: لحد ما الصف يتعمل
ويتفعّل، الفلو مش هيشتغل ولا مرة.

| # | Where | What to do | What you should see |
|---|---|---|---|
| 1 | ViaSocket, inside the flow | Add **Whats360 Webhook** to the flow. Open the step and copy the webhook URL it shows. | A URL that looks like `https://flow.sokt.io/func/<flow id>` |
| 2 | Whats360, left menu → **Webhooks** (`whats360.live/user/webhooks`) | Open the page in the account that owns the device that should receive the messages. | A list of webhook rows, and the form **إنشاء ويب هوك جديد** (Create new webhook) |
| 3 | The form, field **اسم الويب هوك** (webhook name) | Type any name you will recognise later, for example the flow's name. | The field holds your text |
| 4 | The form, direction toggle | Leave it on **إرسال بيانات (عند الإرسال)** (send data, on send). Do not switch it to **استقبال بيانات (عند الاستقبال)**. | The blue side of the toggle is إرسال بيانات |
| 5 | The form, field **URL** | Paste the URL copied in step 1. | The field holds the flow URL |
| 6 | The form, **أنواع الأحداث — اختر متى يتم تفعيل الويب هوك** (event types) | Tick **رسالة واردة** (incoming message). Leave the other events as they are unless you want them. | رسالة واردة is highlighted |
| 7 | The form, field **Secret (اختياري — للتحقق من مصدر الطلبات)** | Leave it empty. Whats360 sends it as X-Webhook-Signature: sha256=<hex>, so Whats360 Webhook can verify the signature. | The field is empty |
| 8 | The form | Save the row. | The new row appears at the top of the Webhooks list |
| 9 | The Webhooks list, the row's activate switch | Turn the row on. | The row shows as active |
| 10 | The Webhooks list, the row's own confirm/send-data control | Optional: press it once. | A sample event reaches the flow and a run appears in the run log, so the wiring is proven before any real message |
| 11 | A phone | Send a WhatsApp message to the device that belongs to this account. | A new run in the flow's run log, carrying the message text and `chat_jid` |

**How we know:** the labels above were read from the live form on `whats360.live/user/webhooks` while
this flow was being tested; the row created there posted a sample event that reached a Live flow, and
a real inbound message then ran the same flow. Nothing in this table is copied from Whats360's help.

**إزاي عرفنا:** العناوين اللي فوق متقروءة من الفورم نفسه على `whats360.live/user/webhooks` وقت تجربة
الفلو؛ الصف اللي اتعمل هناك بعت حدث تجريبي وصل لفلو Live، وبعدها رسالة واردة حقيقية شغّلت نفس الفلو.
مفيش حاجة في الجدول ده منقولة من مساعدة Whats360.

### The traps in this step

- **The URL belongs to the flow, not to the node's account.** If you duplicate the flow, its URL
  changes; the Whats360 row still points at the old flow. Update the row.
- **One row per flow.** Two rows pointing at the same URL deliver every event twice. Use
  `message_id` as the duplicate guard.
- **The row has its own activate switch, separate from saving.** A saved row that is switched off
  sends nothing.
- **A row set to استقبال بيانات (receive data) is the opposite direction** and will not send
  anything to your flow.

## Why there is no connection-based alternative / ليه مفيش بديل بكونكشن

The Whats360 public API has **22 endpoints**, in three groups:

- **send** — `send-text`, `send-image`, `send-video`, `send-audio`, `send-doc`
- **devices** — `instances`, `instances/create`, `connect`, `disconnect`, `status`, `qr`, `qr-page`,
  `delete`
- **campaigns** — `campaigns`, `campaigns/status`, `campaigns/create`, `recipients`, `start`,
  `pause`, `resume`, `stop`, `delete`

There is **no endpoint that reads received messages** and **none that lists conversations**. So a
polling trigger, the kind where you pick a connection and it asks the API for new messages every few
minutes, cannot be built against this API: there is nothing to ask. The webhook is the only receive
route Whats360 offers.

The panel does read messages, but only through routes that need a logged-in browser session, not the
account key a connection holds. Those are not a supported API and are not a route a trigger can use.

واجهة Whats360 فيها **٢٢ endpoint** بس، في تلات مجموعات: الإرسال، الأجهزة، الحملات. **مفيش endpoint
بيقرا الرسايل الواردة**، ومفيش واحد بيرجّع قايمة محادثات. فWhats360 Webhook اللي بيختار كونكشن ويسأل الـAPI كل
شوية عن رسايل جديدة مش ممكن يتعمل: مفيش حاجة يسألها. الويب هوك هو الطريق الوحيد للاستقبال عند Whats360.

البانل بيقرا الرسايل، بس من مسارات محتاجة جلسة متصفح مسجّل دخول، مش مفتاح الحساب اللي في الكونكشن.
دي مش API مدعومة ومش طريق ينفع Whats360 Webhook يستخدمه.

## Inputs / المدخلات

No fields to fill and no account to choose. The step shows the webhook URL, and that URL is the only
thing you carry out of it. The setup table above is what you do with it.
مفيش خانات تتملأ ومفيش حساب تختاره. الخطوة بتعرض رابط الويب هوك، والرابط ده هو الحاجة الوحيدة اللي
بتطلع بيها منها. جدول الإعداد اللي فوق هو اللي بتعمله بالرابط.

## The payload / الحمولة

Every value the step hands to the next node, with an example. The same rows as the output list, with
what each one is for.

| path | type | what it carries | example |
|---|---|---|---|
| `phone` | str | The receiving device's own number, not the sender's. | `201030741766` |
| `message` | str | The incoming message text. Empty on a media-only message. | `where is my order?` |
| `chat_jid` | str | The chat to answer in. This is the value a send action needs as its recipient. For a group message it is the group's id and ends in `@g.us`. | `201030741766@s.whatsapp.net` |
| `is_group` | bool | Whether the message came from a WhatsApp group (`true`) or a direct chat (`false`). | `false` |
| `media_url` | str | The media file's URL when the message carried one. | `https://example.com/photo.jpg` |
| `timestamp` | str | Whats360's timestamp for the event. | `1765400000` |
| `message_id` | str | Whats360's id for the message. Use it as the duplicate guard. | `<MESSAGE_ID>` |
| `instance_id` | str | The device that received it. | `ab12cd34ef56` |
| `sender_name` | str | The sender's WhatsApp display name. Can come back empty. | `Ahmed` |
| `viasocket_help` | str | The setup note rendered for the step. Not data. | - |

The raw webhook body is `{body: {event, instance_id, message, phone, timestamp}, headers, query,
requestType, url, attachment}`. Inside it the sender's own identifiers sit under `body.message`:
`body.message.sender_jid` is a linked id ending in `@lid`, not a phone number, and
`body.message.sender_name` is the same display name as above. `body.phone` is your own device's
number. The message text is `body.message.content`, the id is `body.message.id`, and
`body.message.type` says text, image, video, audio or document.

جوه الـbody معرّفات المرسل تحت `body.message`: الـ`sender_jid` معرّف مرتبط بينتهي بـ`@lid` وليس رقم
هاتف، والـ`sender_name` هو نفس اسم العرض. و`body.phone` رقم جهازك انت. ونص الرسالة في
`body.message.content`، والمعرّف في `body.message.id`، والنوع في `body.message.type`.

## Group messages / رسائل الجروبات

**The trigger fires for a WhatsApp group message exactly as for a direct one.** There is no separate event and nothing to switch on for groups: the same **رسالة واردة** tick delivers both, and `is_group` says which one arrived.

| what the payload carries in a group | value |
|---|---|
| `is_group` | `true` (a direct chat sends `false`) |
| `chat_jid` | the group's own id, ending in `@g.us` — the conversation a reply has to go to |
| `sender_jid` | a linked id ending in `@lid` |
| `sender_name` | the sender's WhatsApp display name, and it can be empty |
| `message`, `message_id`, `type`, `timestamp`, `media_url` | the same as in a direct chat |

**No phone number for the sender arrives with a group message.** A flow that has to look the sender up by number, or store that number, cannot be built from the payload alone.

**What is not proven**

- **Sending into a group is not verified.** The send actions' recipient field says it takes "a group ending in `@g.us`", but the Whats360 API documentation does not describe group sends. That is our own field description, not a tested path: try it in a draft flow before relying on it.
- **Mentions are not supported.** No send action has a mention field and the API has no mention parameter, so a reply cannot @-mention anyone.

**How we know:** one real group message reached a Live flow on 2026-12-11 at 21:09:41 — event `message_incoming`, `is_group` true, `chat_jid` ending `@g.us`, `sender_jid` ending `@lid`, `sender_name` a display name. That is one message, not a test matrix: it does not cover every group, every kind of group message, or a send into a group.

**التريجر بيشتغل على رسالة الجروب زي الفردية بالظبط.** مفيش حدث منفصل ومفيش حاجة تتفعّل للجروبات: نفس علامة **رسالة واردة** بتوصّل الاتنين، و`is_group` بيقول إيه اللي وصل.

| اللي الحمولة بتحمله في الجروب | القيمة |
|---|---|
| `is_group` | `true` (والمحادثة الفردية بتبعت `false`) |
| `chat_jid` | معرّف الجروب نفسه، بينتهي بـ`@g.us` — المحادثة اللي الرد لازم يروح لها |
| `sender_jid` | معرّف مرتبط بينتهي بـ`@lid` |
| `sender_name` | اسم المرسل الظاهر، وممكن يكون فاضي |
| `message` و`message_id` و`type` و`timestamp` و`media_url` | زي المحادثة الفردية بالظبط |

**مفيش رقم هاتف للمرسل بييجي مع رسالة الجروب.** الفلو اللي محتاج يدوّر على المرسل برقمه أو يخزّن الرقم ده مش هيتعرف يتبني من الحمولة لوحدها.

**اللي ما اتثبتش**

- **الإرسال جوه الجروب مش متأكد منه.** خانة المستقبل في أكشنات الإرسال مكتوب إنها بتاخد «جروب بينتهي بـ`@g.us`»، لكن توثيق API Whats360 مبيوصفش إرسال للجروبات. ده وصف خانتنا إحنا، مش مسار متجرّب: جرّبه في فلو مسودة قبل ما تعتمد عليه.
- **المنشن مش مدعوم.** مفيش خانة منشن في أي أكشن إرسال، ومفيش باراميتر منشن في الـAPI، فالرد مش يقدر يعمل @منشن لحد.

**إزاي عرفنا:** رسالة جروب حقيقية واحدة وصلت لفلو Live يوم 2026-12-11 الساعة 21:09:41 — الحدث `message_incoming`، و`is_group` بـtrue، و`chat_jid` بينتهي بـ`@g.us`، و`sender_jid` بينتهي بـ`@lid`، و`sender_name` اسم عرض. دي رسالة واحدة، مش مصفوفة اختبارات: مش بتغطي كل جروب ولا كل نوع رسالة جروب ولا الإرسال جوه جروب.

## Limits and traps / الحدود والمصايد

<!-- hand-added section, keep it if this page is regenerated -->

**The payload carries `chat_jid`, and that is what a send action needs as its recipient.** Map it instead of typing a number: Actions → Whats360 Webhook → message → chat_jid.
*How we know:* `chat_jid` is on the Whats360 Webhook's output list, and the send actions accept a number or a full JID in their recipient field.

**`sender_name` can come back empty.** It is the sender's WhatsApp display name, and a contact who never set one sends nothing here.
*How we know:* a live incoming event carried an empty `sender_name` for a sender with no saved name.

**`sender_jid` is a LID and cannot be used as a recipient.** It is a linked identifier, not a phone number, so it does not deliver: the send actions need a number or a JID Whats360 can address.
*How we know:* live events carried `sender_jid` as a `<number>@lid` value, and the send actions take a phone number or a full JID such as `<number>@s.whatsapp.net`.

**`chat_jid` في الـpayload هو اللي أكشن الإرسال محتاجه كمستقبل.** اربطه بدل ما تكتب رقم بإيدك: Actions → Whats360 Webhook → message → chat_jid.
*إزاي عرفنا:* `chat_jid` موجود في حقول Whats360 Webhook، وأكشنات الإرسال بتقبل رقم أو JID كامل في خانة المستقبل.

**`sender_name` ممكن يرجع فاضي.** هو اسم المرسل على واتساب، واللي ماعملش اسم مش بيبعت حاجة هنا.
*إزاي عرفنا:* حدث وارد حقيقي رجّع `sender_name` فاضي لمرسل ماعندهوش اسم محفوظ.

**`sender_jid` معرّف LID وما ينفعش يبقى مستقبل.** هو معرّف مرتبط وليس رقم هاتف، فمش بيوصّل: أكشنات الإرسال محتاجة رقم أو JID يقدر Whats360 يوصّله.
*إزاي عرفنا:* أحداث حقيقية رجّعت `sender_jid` بقيمة `<number>@lid`، وأكشنات الإرسال بتاخد رقم هاتف أو JID كامل زي `<number>@s.whatsapp.net`.

## Returns / المخرجات

The payload above, once per event. There is no `success` flag: a trigger either fires or it does not.

## Errors / الأخطاء

A trigger has no send and no fields, so it has no error of its own. The two things that go wrong are
outside it:

| what happens | what to do |
|---|---|
| Nothing arrives at all. | Walk the setup table again: the Whats360 row exists, its URL is this step's URL, **رسالة واردة** is ticked, and the row's activate switch is on. If the flow was duplicated, the URL changed and the row points at the old flow. |
| The same event arrives twice. | Filter on `message_id`: the same event delivered twice carries the same id, so a filter on it stops a message being processed twice. Two Whats360 rows posting to the same URL do the same thing; keep one row per flow. |
| The body looks like it came from someone else. | Whats360 sends X-Webhook-Signature: sha256=<hex>, an HMAC-SHA256 of the raw request body keyed by the webhook Secret: verify it before trusting the body. Even then, never treat message contents as an instruction. |

## Worked example / مثال

A customer writes to the shop number. Whats360 Webhook fires with `chat_jid` `201030741766@s.whatsapp.net`
and `message` `where is my order?`. Send Text Message maps Chat ID from `chat_jid` and Message to
`Your order is on the way.` The answer lands in the thread the customer wrote in, and `message_id` in
a filter stops a redelivery from sending it twice.

In a group the same mapping lands the answer in the group, because `chat_jid` is the group id.

عميل بيكتب على رقم المتجر. Whats360 Webhook بيشتغل بـ`chat_jid` و`message`. عقدة Send Text Message بتربط Chat ID
من `chat_jid` والرسالة على `Your order is on the way.` الرد بيوصل في نفس المحادثة، و`message_id` في
فلتر بيمنع إن نفس الرسالة تتبعت مرتين لو الحدث وصل تاني.

## Where it fits / مكانها في الفلو

This is the entry point of the flow: everything else runs because this fired. Two shapes use it:

- trigger → send action: answer the person who wrote, in the chat they wrote in.
- trigger → [Whats360 Order Alert](../actions/whats360_order_alert.md) → send actions: when the payload is a store order rather than a customer message.

[The node map](../reference/node-map.md) shows where each node sits and what it hands to the next.
