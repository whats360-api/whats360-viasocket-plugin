# Templates

Blueprints for the workflows built on the Whats360 app, written so another person can rebuild the
same flow in their own workspace. Arabic version: [README-ar.md](README-ar.md).

A blueprint is a hand-written recipe, not an importable file. Section 3 explains why.

> ⚠️ إرسال فردي: رقم واحد ورسالة واحدة. ممنوع تستخدمها لقايمة مستلمين، لأنها بتبعت ورا بعضها من غير فواصل. للإرسال الجماعي استخدم نود الحملات.
>
> ⚠️ Single send only: one recipient, one message. Do not use with a recipient list, sends fire back to back with no spacing. Use the campaign action for bulk sends.


---

## 0) First: the Whats360 Webhook's one manual step

**Whats360 Webhook** makes its own webhook URL. You then paste that URL into your Whats360 account.
Nothing else connects the two, no API can create that row for you, so this step is required and it is
done by hand, in this order:

1. **ViaSocket, inside the flow:** add **Whats360 Webhook**, open the step, copy the URL it shows
   (`https://flow.sokt.io/func/<flow id>`).
2. **Whats360, left menu -> Webhooks** (`whats360.live/user/webhooks`): the form **إنشاء ويب هوك جديد**
   (Create new webhook) is at the top of the page.
3. **اسم الويب هوك** (webhook name): type any name you will recognise, for example the flow's name.
4. Leave the direction on **إرسال بيانات (عند الإرسال)** (send data, on send). Do not switch it to
   **استقبال بيانات (عند الاستقبال)**.
5. **URL**: paste the URL from step 1.
6. **أنواع الأحداث - اختر متى يتم تفعيل الويب هوك**: tick **رسالة واردة** (incoming message). Leave the
   other events as they are.
7. **Secret (اختياري - للتحقق من مصدر الطلبات)**: set it to a value of your own. Whats360 sends it
   as X-Webhook-Signature: sha256=<hex>, an HMAC-SHA256 of the raw body, so the trigger can verify the signature.
8. Save the row. The new row appears at the top of the Webhooks list.
9. Turn the row on with its activate switch. The row shows as active.
10. Send a WhatsApp message to the device that belongs to that account. A new run appears in the flow's
    run log, carrying the message text and `chat_jid`.

**Group messages arrive on the same row.** `is_group` is `true`, `chat_jid` is the group's id ending in
`@g.us`, and the sender comes as a `@lid` id with a display name and no phone number. Mentions are not
supported by the send actions, and a send into a group has not been verified against the API. Section,
with the evidence: [docs/triggers/new_incoming_message.md](../docs/triggers/new_incoming_message.md#group-messages--رسائل-الجروبات).

The node holds **no connection, no device and no account field**, and asks for no key. The account is
whichever Whats360 account owns the webhook row that posts to this URL, so there is no dropdown on the
node where an account can be picked. Full page, with the payload and the traps:
[docs/triggers/new_incoming_message.md](../docs/triggers/new_incoming_message.md).

---



---

## 1) What a ViaSocket template is

ViaSocket's help describes a template as a published copy of a workflow's **structure** on the
ViaSocket Templates page, with a URL you can share and unpublish later, created from a flow you have
already built and published.

**This account does not expose that control.** Checked today on the Flows page menu, the builder menu
and the navigation, including while the flow was Live: there is no **Share** and no **Create
Template**. The help documents the feature; the account does not show it. So a published template is
not a route we can offer here, and this folder does not depend on one.

A template carries:

- the workflow's steps, in order
- the apps and events each step uses
- the configuration structure of the steps

A template does **not** carry:

- connected accounts (each person connects their own)
- workflow history or workflow data
- the values typed into fields — the person who opens the template fills those in themselves

That last point is why a blueprint still matters even when a template exists: the template gets you
the shape in one click, and the blueprint tells you what to type into each field.

---

## 2) The routes that exist

**Duplicate — the only copy path that carries connections and values.** The workflow's ⋮ menu has
**Duplicate**, which copies the flow inside the same account. Connections that already exist there
carry over with it; anything missing is picked again.

**No Share, no Create Template.** Measured today: the control ViaSocket's help documents is not in
this account's Flows menu, builder menu or navigation, live flow or not. If it appears later, the
route is the one the help describes.

**No export, no import — in the UI or the API.** Measured today: there is no export action and no
import action anywhere in the product surface this account has, and no endpoint that returns or
accepts a workflow file. The `.json` files in this folder are our own capture of what the platform
stores, not a ViaSocket export format, and nothing here can be fed back into ViaSocket.

The routes that remain for another person are the two this folder is built on: follow a markdown
blueprint by hand, or read the `.json` beside it for the exact stored structure while you rebuild.
Both move structure, never credentials.

---

## 3) The `.json` files here are a reference, not an import format

Two flows in this folder are also stored as `.json`: `blueprint-three-nodes.json` and
`blueprint-order-alert.json`. Each is the flow as ViaSocket holds it — the node order, the app and
event each node uses, the auth and version references, and the field values — with the identifiers
replaced by placeholders: `{{FLOW_ID}}`, `{{ACCOUNT_USER_ID}}`, `{{NODE_FUNCTION_ID_n}}` and
`{{WHATS360_CONNECTION_n_rowytqjdijwn}}`.

**ViaSocket has no import.** There is no file to upload and nothing to paste into an import box, so
these files cannot be loaded into the platform. They are the exact structure a person builds from, and
the reference to compare against while rebuilding: the node order, the field values, and which node
reads which output. The nodes are recreated by hand in the builder.

Neither `.json` carries the trigger node: the entry point is recorded only as `flow.trigger` with
`triggerType` webhook, so what the trigger receives, group messages included, is documented in the
markdown blueprint and on the trigger page, not in the JSON.

That is also why the markdown blueprint still comes first. The `.json` answers "what exactly was in
that field"; the markdown answers "what do I do next", in order, with the traps named.

---

## 4) The no-secrets rule

No blueprint in this folder contains, and none may contain:

- API keys or tokens
- connection ids or connection names tied to an account
- device ids or device names tied to an account
- real phone numbers, real chat ids or real message content from a customer

Where a connection, a device or a number is needed, the blueprint says **pick your own**. Message ids
in worked examples are kept because they prove a run happened and they identify nothing personal.

---

## 5) The blueprints

- [from-trigger-to-sender.md](from-trigger-to-sender.md) · [بالعربي](from-trigger-to-sender-ar.md) —
  a WhatsApp message arrives and the flow answers the same chat with text, image, video, audio and
  document. One trigger, five send nodes.
- [from-sheet-to-sender.md](from-sheet-to-sender.md) · [بالعربي](from-sheet-to-sender-ar.md) — a webhook fires, the flow reads a Google Sheet and sends one message per row. One trigger, List Rows in Sheet, one send node per row.
The two flows below also carry their stored structure as `.json`, beside the markdown:
`blueprint-order-alert.json` (internal flow title "WhatsApp order alert with media replies") and
`blueprint-three-nodes.json` (internal flow title "Blueprint - Three Nodes"). Neither file can be
imported — see section 3 — and both are scrubbed: placeholders only, no phone numbers, no device ids,
no connection ids, no tokens.

- [from-order-alert-to-sender.md](from-order-alert-to-sender.md) · [بالعربي](from-order-alert-to-sender-ar.md)
  — the reference workflow that ran green on 2026-12-11 at 19:05: a webhook trigger, then Whats360
  Order Alert, then the five sends in this order, Send Text, Send Image, Send Video, Send Audio, Send
  Document, all to the same recipient. The device is picked on each send node, not once for the flow,
  and the media nodes take their URL from the Order Alert node's `media_url`. That run sent from two
  devices of one account and the recipient saw two separate threads.
- [blueprint-three-nodes.md](blueprint-three-nodes.md) · [بالعربي](blueprint-three-nodes-ar.md) —
  "Blueprint - Three Nodes": a webhook trigger and three send nodes on two connections and three
  devices, two of those devices inside the same connection. It shows the connection and the device as
  two separate choices, each made per node.

---

## 6) One connection, one account

One ViaSocket connection is tied to a single Whats360 account. That account may hold several
devices, and the sending device is chosen per send action. A flow can use more than one connection,
one per node, so a flow can send from two different Whats360 accounts. Each node stores the
connection you pick for it.

*How we know:* two Google Sheets nodes on two different Google accounts in one flow ran green in a
single run and each returned its own account's data, and two Whats360 nodes in one flow each saved a
different connection reference. The earlier claim that a flow runs on one account came from a misread
of the builder, not from a test.

Measured on a multi-device account: one flow run sent from two different devices in the same run,
Send Text from one device and Send Image, Audio and Document from another, all to the same
recipient, and the receiving inbox showed two separate threads, one per sending number. The send
action's Device field is a required single-select that lists every device on the account.

## Sources

- ViaSocket, Create and Share a Template of Your Workflow:
  https://viasocket.com/help/workflow/managing-workflows-1/create-and-share-a-template
- ViaSocket, Duplicate your workflow:
  https://viasocket.com/help/workflow/managing-workflows-1/duplicate-your-workflow
