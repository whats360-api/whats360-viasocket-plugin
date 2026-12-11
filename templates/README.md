# Templates

Blueprints for the workflows built on the Whats360 app, written so another person can rebuild the
same flow in their own workspace. Arabic version: [README-ar.md](README-ar.md).

A blueprint is a hand-written recipe, not an importable file. Section 3 explains why.

> ⚠️ إرسال فردي: رقم واحد ورسالة واحدة. ممنوع تستخدمها لقايمة مستلمين، لأنها بتبعت ورا بعضها من غير فواصل. للإرسال الجماعي استخدم نود الحملات.
>
> ⚠️ Single send only: one recipient, one message. Do not use with a recipient list, sends fire back to back with no spacing. Use the campaign action for bulk sends.


---

## 1) What a ViaSocket template is

A template is a published copy of a workflow's **structure** on the ViaSocket Templates page, with a
URL you can share and unpublish later. It is created from a flow you have already built and
published.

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

## 2) The two supported routes

**Route A — publish the flow as a template.** In the flow list, open the workflow's ⋮ menu, choose
**Share**, then **Create Template**. The workflow is published on the ViaSocket Templates page and
you get a URL to share. **Template** at the top-right of the workflow edits its details (up to three
categories plus instructions). **Unpublish Template** removes it from the public listing.

**Route B — duplicate the flow.** The same ⋮ menu has **Duplicate**, which copies the flow into the
same or another workspace. Connections that already exist in the destination workspace carry over;
anything missing is picked again there.

Both routes move structure, never credentials or field values.

---

## 3) There is no JSON export or import

ViaSocket has no JSON export and no JSON import for workflows. There is no file to download, no file
to upload, and nothing to paste into an import box. Anyone who expects a `.json` will not find one.

So the blueprint is the artifact: a person follows it by hand, node by node. Written well, that is
minutes, not hours — one trigger, five sends, thirteen field mappings. Each blueprint states its node
count and its mappings so the effort is visible before anyone starts.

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
