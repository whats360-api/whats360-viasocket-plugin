# Blueprint: From Order Alert to Sender (Whats360 on ViaSocket)

Blueprint for ViaSocket · Arabic version: [from-order-alert-to-sender-ar.md](from-order-alert-to-sender-ar.md) · How templates and blueprints work here: [README.md](README.md)

> ⚠️ إرسال فردي: رقم واحد ورسالة واحدة. ممنوع تستخدمها لقايمة مستلمين، لأنها بتبعت ورا بعضها من غير فواصل. للإرسال الجماعي استخدم نود الحملات.
>
> ⚠️ Single send only: one recipient, one message. Do not use with a recipient list, sends fire back to back with no spacing. Use the campaign action for bulk sends.

The reference workflow: a store posts an order at a webhook, Whats360 Order Alert turns the payload
into the values the sends need, and five send nodes deliver text, image, video, audio and document to
that one customer. The sending device is picked on each send node, not once for the flow, so one flow
can send from two devices of the same account.

This blueprint contains no API keys, no connection ids, no device ids and no real phone numbers. Every
placeholder is obviously fake: `201030741766` for a number, `ab12cd34ef56` for a device id,
`store-2` for a device name.

---

## What you build

Order of nodes, exactly as the reference run:

1. Webhook trigger (ViaSocket, or Whats360 > Whats360 Webhook)
2. Whats360 Order Alert
3. Send Text Message
4. Send Image
5. Send Video
6. Send Audio
7. Send Document

One trigger, one translator, five sends. The five sends are siblings after the Order Alert node, and
every one of them takes the same recipient.

---

## Node 1 - the webhook trigger

* Connection: **none.** Whats360 Webhook holds no connection, no device and no account field.
* Copy the **Webhook URL** Whats360 Webhook shows. In Whats360, on **Webhooks**, create the row with
  direction **إرسال بيانات (عند الإرسال)**, paste that URL, tick **رسالة واردة**, save it, then turn the
  row on. That row is what binds the account; the node cannot choose one. Every label, in order:
  [Whats360 Webhook](../docs/triggers/new_incoming_message.md).
* For a store's order-created event, give the same URL to the store instead of creating the row.

Whats360 Webhook receives; the Order Alert node does not. Whats360's `hookurl` only records an address and
does not forward events, so the URL the store is given is always this node's.

---

## Node 2 - Whats360 Order Alert

* Connection: **pick your own Whats360 connection**
* Template: `shopify` or `woocommerce`, or `custom` if the store's payload uses its own names
* Source data: map Whats360 Webhook body here
* Message: `Order {{order}} for {{name}} is confirmed, total {{total}} EGP.`
* Media path: the payload field that holds the invoice or label URL, for example `$.invoice_url`

What it hands to the five send nodes:

| output | example | where it goes |
|---|---|---|
| `phone` | `201030741766` | Chat ID on every send node |
| `name` | `Ahmed` | inside `{{name}}`, already filled in `message` |
| `message` | `Order 1042 for Ahmed is confirmed, total 540.00 EGP.` | Message on Send Text, Caption on the media sends |
| `media_url` | `https://example.com/invoice-1042.pdf` | the URL field on the media sends |
| `media_type` | `document` | which media send to use |

The three path fields take a JSONPath or an already-resolved value. If the builder turns a typed path
into a variable chip, map the value itself instead: that is what the second form is for.

---

## Nodes 3 to 7 - the five send actions

Common to all five:

* Connection: **pick your own Whats360 connection**
* Device: **pick your own device, on each node separately.** This is the point of the shape: two send
  nodes can send from two different devices of the same account in the same run, and the recipient
  sees one thread per sending number.
* Chat ID: mapped from the Order Alert node's `phone`

Per node:

| node | field | mapped from |
|---|---|---|
| Send Text Message | Message | Order Alert > `message` |
| Send Image | Image URL | Order Alert > `media_url` |
| Send Image | Caption | Order Alert > `message` |
| Send Video | Video URL | Order Alert > `media_url` |
| Send Video | Caption | Order Alert > `message` |
| Send Audio | Audio URL | Order Alert > `media_url` |
| Send Document | Document URL | Order Alert > `media_url` |
| Send Document | Caption | Order Alert > `message` |

Send Audio has no caption field, so it carries the audio only; if the customer should also read the
order text, that text goes in the Send Text Message node.

Media URLs must be public links Whats360 can fetch. A link behind a login fails at the media node.

---

## What the reference run showed

The flow this blueprint describes ran green in a single run on 2026-12-11 at 19:05: all six steps in
one pass, in this order, in 4.3 seconds. Send Text and Send Video went out from one device, Send
Image, Send Audio and Send Document from another, all to the same recipient, and the receiving inbox
showed two separate threads, one per sending number. That is the whole point of setting the device per
node rather than once for the flow.

---

## Before you rely on it

- The five sends fire back to back with no spacing, and a flow is aborted at 50 seconds. This shape is
  for one order at a time. A list belongs in a campaign.
- If the recipient is the sending device's own number, the message lands in that account's self chat,
  not with a customer.
- Every send action reports failures in band: the HTTP status and the server's own text, unchanged.
  `403` means only "limit reached (messages or requests)".

---

## Sources

- [The Order Alert node page](../docs/actions/whats360_order_alert.md) — every field, the outputs, the
  six error messages and the V4 path behaviour.
- [The node map](../docs/reference/node-map.md) — where these seven nodes sit and what each hands on.
- ViaSocket, Create and Share a Template:
  https://viasocket.com/help/workflow/managing-workflows-1/create-and-share-a-template
