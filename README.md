# Whats360 — WhatsApp API (viaSocket plug)

Source of truth: the live ViaSocket app definition, exported to `manifest/whats360-manifest.json`.
This repository is generated from that manifest, not written by hand.

- Marketplace: https://viasocket.com/integrations/whats360
- App id: `<ROW_ID>` · slug `whats360` · org <ORG_ID>
- Status: published · audience Public · **26 published actions + 5 published triggers = 31 published items**, confirmed against the live rows on 2026-12-13T17:50Z. One more action, `chatbot` (`<ROW_ID>`), is unpublished and empty (version null, code length 0): it is not part of the live app and is documented as a note only. Order Collector is V11 `<ROW_ID>`. Whats360 Order Alert was added to the manifest by hand on 2026-12-12, marked `hand_added` with its provenance, and the next real export replaces that entry.
- Connection: Basic (token + device id), preferred version `<ROW_ID>`
- Manifest generated: 2026-12-12T00:30:00Z · Order Collector entry added 2026-12-13

## Layout

- `manifest/whats360-manifest.json` — machine-readable app definition: every action and trigger with inputs, outputs, version ids, plus listing, auth and webhook facts.
- `docs/actions/*.md`, `docs/triggers/*.md` — one page per item, generated from the manifest.
- `docs/audit/whats360-audit-report.md` — the six-check audit and its verdict.
- `docs/audit/re-audit-2026-12-11.md` — the re-audit after the numbered options pair: security scan, documentation surfaces, cleanup state and the current unproven list.
- `docs/reference/dashboard-sweep.md` — what else the dashboard and API surface can do, and the two candidate additions that were not built.
- `docs/reference/plug-overview.md` — the front door: what the plug is, how a connection works (one connection, one account, and a flow can use several), how to get the webhook URL, the support block and the known limits (Arabic: `-ar.md`).
- `docs/reference/node-map.md` — the seven nodes that make a flow, the order they run in, which one for which job, what each hands to the next, and the two things measured rather than described (Arabic: `-ar.md`).
- `docs/reference/build-decisions.md` — the standing rules and build decisions for this plug and for every workflow-platform plug after it (Zapier, Make, n8n): what was settled, what was proven by test, what stays unproven and why.
- `docs/reference/subscription-and-failure-signals.md` — the documented error codes, the in-band 403 reporting, and the no-polling decision.
- `docs/actions/numbered-options.md` — the numbered options pair and what it actually does.
- `docs/actions/group-sender.md` · [بالعربي](docs/actions/group-sender-ar.md) — the Group Sender node: send into a group, keyword replies with the rule grammar and the matching behaviour, the per-rule reply types and their extensions, the media limits, the two-flow shape and the save-vs-publish trap. The webhook device and the reply device can differ (the reply goes out from the device chosen on the node, which must be in the group), and The node ignores its own messages: a message that comes from the same device that sends the reply still reaches the flow, and the node skips it without replying.
- `docs/reference/whats360-reply-to-patch.md` — reference patch for reply support, kept for the record; the Whats360 server code is closed, so it is not applied.
- `docs/nodes/` — the two flow nodes, in Arabic and English: the collect-info node and the chat-bot node of the shipping flow.
- `templates/` — workflow blueprints another person can follow by hand, with a README on what a ViaSocket template carries, the two supported routes and the no-secrets rule (Arabic: `README-ar.md`).
- `docs/reference/incoming-message-and-send-actions.md` — the Whats360 Webhook node field by field, how a variable binds through the mapping icon, the per-action mapping for the five send actions, the media URL rule and the `{name}` trap (Arabic: `-ar.md`).
- `assets/whats360-icon-512.png` — the icon used in the listing.
- `guide/1-whats360-guide.pdf` · [HTML](guide/whats360-guide.html) — the bilingual guide generated from the same manifest: the single-send warning, how sending works, the campaign defaults, every action and trigger with each field's help, and the known limits.
- `guide/2-whats360-guide-final.pdf` · [HTML](guide/whats360-guide-final.html) — the same guide with the Arabic headings first.
- `guide/4-whats360-nodes-guide-ar.pdf` — the Arabic node guide, 101 pages: one chapter per node with its fields, keyword and reply rules, limits, traps and common mistakes, and two screenshots per node (the node in the flow and its panel).

## Start here

- [The plug at a glance](docs/reference/plug-overview.md) · [بالعربي](docs/reference/plug-overview-ar.md) — what the app is, the connection model, the webhook URL, support.
- [The nodes and how they fit together](docs/reference/node-map.md) · [بالعربي](docs/reference/node-map-ar.md) — the seven nodes, the order they run in, and what each hands on.

## Flow nodes

Two nodes built on this app, documented end to end in both languages. They are flow nodes, not
marketplace items: you build them in a flow the same way the pages describe.

- [The collect-info node «جمع المعلومات»](docs/nodes/collect-info.md) · [بالعربي](docs/nodes/collect-info-ar.md) — a guided Arabic conversation (start keyword, ordered questions, a per-question error message, state in ViaSocket Memory, the finished order to one number).
- [The chat-bot node of the شحن flow](docs/nodes/chat-bot-shipping.md) · [بالعربي](docs/nodes/chat-bot-shipping-ar.md) — keyword matching with a catch-all path that sends nothing on an unmatched message.
- [Whats360 Order Alert](docs/actions/whats360_order_alert.md) · [بالعربي](docs/actions/whats360_order_alert-ar.md) — the seventh item and the only one that is a translator: a store posts an order at Whats360 Webhook, this node turns the payload into phone, name, message, media_url and media_type, and the send actions take it from there. Published V10 in the app (action `<ROW_ID>`); its manifest entry is hand-added with the version read from the owner, not from the hub, because the hub was down.

## Actions (26)

> ⚠️ إرسال فردي: رقم واحد ورسالة واحدة. ممنوع تستخدمها لقايمة مستلمين، لأنها بتبعت ورا بعضها من غير فواصل. للإرسال الجماعي استخدم نود الحملات.
>
> ⚠️ Single send only: one recipient, one message. Do not use with a recipient list, sends fire back to back with no spacing. Use the campaign action for bulk sends.

- [Whats360 Order Alert](docs/actions/whats360_order_alert.md) · [بالعربي](docs/actions/whats360_order_alert-ar.md) — turns a store order payload into the five values the send actions use
- [Group Sender](docs/actions/group-sender.md) · [بالعربي](docs/actions/group-sender-ar.md) — sends into a group, with keyword replies and the rule grammar; the reply can go out from a different device than the webhook row, and «النود بتتجاهل رسايلها»
- [Send Text Message](docs/actions/send_text_message.md) · [بالعربي](docs/actions/send_text_message-ar.md)
- [Send Image](docs/actions/send_image.md) · [بالعربي](docs/actions/send_image-ar.md)
- [Send Video](docs/actions/send_video.md) · [بالعربي](docs/actions/send_video-ar.md)
- [Send Audio](docs/actions/send_audio.md) · [بالعربي](docs/actions/send_audio-ar.md)
- [Send Document](docs/actions/send_document.md) · [بالعربي](docs/actions/send_document-ar.md)
- [Send Numbered Options](docs/actions/send_numbered_options.md) · [بالعربي](docs/actions/send_numbered_options-ar.md)
- [List Devices](docs/actions/list_devices.md) · [بالعربي](docs/actions/list_devices-ar.md)
- [Get Device Status](docs/actions/get_device_status.md) · [بالعربي](docs/actions/get_device_status-ar.md)
- [Get Device QR Code](docs/actions/get_device_qr.md) · [بالعربي](docs/actions/get_device_qr-ar.md)
- [List Campaigns](docs/actions/list_campaigns.md) · [بالعربي](docs/actions/list_campaigns-ar.md)
- [Get Campaign Status](docs/actions/get_campaign_status.md) · [بالعربي](docs/actions/get_campaign_status-ar.md)
- [Create Campaign](docs/actions/create_campaign.md) · [بالعربي](docs/actions/create_campaign-ar.md)
- [Add Campaign Recipients](docs/actions/add_campaign_recipients.md) · [بالعربي](docs/actions/add_campaign_recipients-ar.md)
- [Start Campaign](docs/actions/start_campaign.md) · [بالعربي](docs/actions/start_campaign-ar.md)
- [Pause Campaign](docs/actions/pause_campaign.md) · [بالعربي](docs/actions/pause_campaign-ar.md)
- [Resume Campaign](docs/actions/resume_campaign.md) · [بالعربي](docs/actions/resume_campaign-ar.md)
- [Stop Campaign](docs/actions/stop_campaign.md) · [بالعربي](docs/actions/stop_campaign-ar.md)
- [Delete Campaign](docs/actions/delete_campaign.md) · [بالعربي](docs/actions/delete_campaign-ar.md)
- [Create Device](docs/actions/create_device.md) · [بالعربي](docs/actions/create_device-ar.md)
- [Connect Device](docs/actions/connect_device.md) · [بالعربي](docs/actions/connect_device-ar.md)
- [Disconnect Device](docs/actions/disconnect_device.md) · [بالعربي](docs/actions/disconnect_device-ar.md)
- [Delete Device](docs/actions/delete_device.md) · [بالعربي](docs/actions/delete_device-ar.md)
- [Order Collector](docs/actions/order_collector.md) · [بالعربي](docs/actions/order_collector-ar.md) — runs a guided WhatsApp order conversation in ViaSocket Memory and sends every message itself: the next question, the invalid-answer message and the finished order, then the same order to a number and to a group; no send node needed
- [Chatbot](docs/actions/chatbot.md) · [بالعربي](docs/actions/chatbot-ar.md) — answers a direct message from keyword rules, text or media, optional quote (technical key `match_numbered_reply`; that page is a short pointer to this one)

## Triggers (5)

Each trigger has an Arabic page next to its English one. Triggers have **no connection and no device by design**: the panel carries Perform and a link message, because the Whats360 API has no endpoint that reads received messages, so receiving is a webhook and the account and device are bound in the Whats360 webhook row.

### Connection and device: the exceptions

Every published action carries a Connection field. Device (`instance_id`, a dropdown) is on every action **except three**:

- **List Devices** has no device: it is the action that returns the devices.
- **Create Device** takes `device_id` instead of `instance_id`, because the device does not exist yet.
- **Whats360 Order Alert** is a payload translator: no connection, no device, no send.

The five triggers have neither, for the reason above.

> ⚠️ إرسال فردي: رقم واحد ورسالة واحدة. ممنوع تستخدمها لقايمة مستلمين، لأنها بتبعت ورا بعضها من غير فواصل. للإرسال الجماعي استخدم نود الحملات.
>
> ⚠️ Single send only: one recipient, one message. Do not use with a recipient list, sends fire back to back with no spacing. Use the campaign action for bulk sends.

- [Whats360 Webhook](docs/triggers/new_incoming_message.md) · [بالعربي](docs/triggers/new_incoming_message-ar.md)
- [Outgoing Message Sent](docs/triggers/outgoing_message_sent.md) · [بالعربي](docs/triggers/outgoing_message_sent-ar.md)
- [Message Send Failed](docs/triggers/message_send_failed.md) · [بالعربي](docs/triggers/message_send_failed-ar.md)
- [Subscription Ending](docs/triggers/subscription_ending.md) · [بالعربي](docs/triggers/subscription_ending-ar.md)
- [Numbered Option Reply](docs/triggers/numbered_option_reply.md) · [بالعربي](docs/triggers/numbered_option_reply-ar.md)

## Known limitations

- Reply to a specific message is not supported: the Whats360 send endpoint has no reply parameter and the server code is closed to changes.
- Whats360's webhook dialog offers an optional Secret described as being for verifying the request
  source, and Whats360 sends it as X-Webhook-Signature: sha256=<hex> (an HMAC-SHA256 of the raw body keyed by that Secret), so Whats360 Webhook can verify it. Use
  `body.message.id` as the duplicate guard.
- An unknown `instance_id` is rejected: a send answers `400 {"error":"instance not found"}` and `instances/status` answers `404` with the same message. Verified 29 December 2026; nothing falls back to another device.

## Contact / التواصل

- Whats360 business WhatsApp: **+201030741766**
- WhatsApp link: **https://wa.me/201030741766**
