# The nodes and how they fit together

<!-- hand-added page, written for the documentation freeze of 2026-12-11. -->

Seven items on this plug are the ones you build a WhatsApp flow out of: one trigger, five send
actions, and one translator. The rest of the app is campaign and device administration, which is
listed at the end. This page is the map: what each node is for, the order they run in, what each one
hands to the next, and which one to pick.

Arabic: [node-map-ar.md](node-map-ar.md).

## The seven, in the order they run

1. **Whats360 Webhook** (trigger) — the only node that receives. It fires when a WhatsApp message
   arrives on a device and hands the flow `chat_jid`, `message`, `sender_name`, `message_id` and the
   media URL. It holds no connection, no device and no account field: it makes its own webhook URL, and
   the account is bound by the Whats360 webhook row that posts to that URL
   ([the setup steps](../triggers/new_incoming_message.md#setup-the-required-manual-step--خطوات-الإعداد-إجباري)). It holds no connection, no device and no account field: it makes its own webhook URL, and
   the account is bound by the Whats360 webhook row that posts to that URL
   ([the setup steps](../triggers/new_incoming_message.md#setup-the-required-manual-step--خطوات-الإعداد-إجباري)).
2. **Whats360 Order Alert** (translator) — takes the payload a webhook trigger received from a store
   and turns it into `phone`, `name`, `message`, `media_url` and `media_type`. It sits after a
   webhook trigger, never instead of one.
3. **Send Text Message** — one recipient, one text.
4. **Send Image** — one recipient, one image from a public URL, optional caption.
5. **Send Video** — one recipient, one video from a public URL, optional caption.
6. **Send Audio** — one recipient, one audio file from a public URL, sent as a voice note.
7. **Send Document** — one recipient, one document from a public URL, optional caption.

Two shapes cover almost everything:

- **Answer a person:** Whats360 Webhook → one or more send actions. The recipient is the Whats360 Webhook's `chat_jid`.
- **Announce a store order:** Whats360 Webhook → Order Alert → send actions. The recipient is the
  node's `phone`, the text is the node's `message`, and any media is the node's `media_url`.

## Which node for which job

| the job | the node | why that one |
|---|---|---|
| Reply in the chat someone just wrote in | Whats360 Webhook → Send Text Message | Whats360 Webhook already carries `chat_jid`, so the reply lands in the right thread |
| Reply in a group someone wrote in | Whats360 Webhook → Send Text Message | in a group `chat_jid` is the group id ending in `@g.us`, so the reply lands in the group; sending into a group is not yet verified against the API |
| Send a picture, a clip, a voice note or a PDF | Send Image / Video / Audio / Document | one node per media type; each takes a public URL, not an upload |
| Send several kinds at once to one person | the send actions, one per kind | they are separate nodes and each one sends once; the tested run sent text, image, video, audio and document to one recipient in under three seconds |
| Turn a Shopify or WooCommerce order into a message | Whats360 Order Alert, then a send action | the node reads the store's own field names and normalises the phone |
| Reach a list of people | the campaign actions, not the send actions | campaign sends are paced on Whats360's side; the send actions fire back to back with no spacing |
| One flow, several sending devices | any send action | the Device field is per node, so a multi-device account can send from a different device on each node |

## What each node hands on

| node | returns | what the next node does with it |
|---|---|---|
| Whats360 Webhook | `phone`, `message`, `chat_jid`, `is_group`, `media_url`, `timestamp`, `message_id`, `instance_id`, `sender_name` | `chat_jid` becomes a send action's recipient; `message` is what was asked; `is_group` says whether it came from a group, where `chat_jid` ends in `@g.us` |
| Whats360 Order Alert | `phone`, `name`, `message`, `media_url`, `media_type` | `phone` becomes the recipient, `message` the text, `media_url` the file, `media_type` tells you which send action to use |
| Send Text Message | `message`, `success`, and the message id and `chat_jid` in the step's response | the id proves the send landed |
| Send Image / Video / Audio / Document | the same shape, plus the media `mime` in the step's response | the same |

Chaining rules that follow from those shapes:

- A node cannot receive. Only Whats360 Webhook receives, so every flow starts at Whats360 Webhook; Order Alert
  has no event of its own and must sit behind one.
- A send action cannot hand anything to another send action that changes the recipient: each one
  sends to the recipient you give it, so the same `chat_jid` or `phone` is mapped into each.
- Order Alert's `media_type` picks the branch: `image` goes to Send Image, `video` to Send Video,
  `audio` to Send Audio, anything else to Send Document.

## Two things measured, not described

**One flow run, two sending devices, two threads.** On a multi-device account, one flow run sent from
two different devices at once: Send Text from one device and Send Image, Audio and Document from
another, all to the same recipient. The receiving inbox showed two separate threads, one per sending
number, and all six steps were green in that run. That is what "the sending device is chosen per send
action" means in practice.

**A node cannot receive.** Only Whats360 Webhook receives. Order Alert has no event, no URL of its own and
no way to be the first step; it reads what a webhook trigger already got. Whats360's `hookurl` only
records an address and does not forward events, so the URL a store is given is always the Whats360 Webhook's.

## Not part of the seven

Campaign administration (Create Campaign, Add Campaign Recipients, Start, Pause, Resume, Stop, Delete,
List Campaigns, Get Campaign Status) and device administration (Create, Connect, Disconnect, Delete,
List Devices, Get Device Status, Get Device QR Code) are documented per item under
[docs/actions](../actions) and in [field-reference.md](field-reference.md). They are what you use to
run a broadcast or to manage the account's devices; they are not the building blocks of a reply flow.

## See also

- [plug-overview.md](plug-overview.md) — what the plug is, how a connection works, how to get the webhook URL.
- [field-reference.md](field-reference.md) — every field of every item with its description and an example.
- [incoming-message-and-send-actions.md](incoming-message-and-send-actions.md) — Whats360 Webhook and the five send actions field by field, with the mapping table.
- [../templates/README.md](../templates/README.md) — blueprints you can rebuild by hand.
