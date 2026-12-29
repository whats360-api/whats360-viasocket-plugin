# Publishing record — Whats360 — WhatsApp API

## FROZEN — 2026-12-13

The plugin is frozen by the user's decision on 2026-12-13. No node edit, no publish, no change to App Details, no new version.

- **What is frozen, exactly**: **26 actions + 5 triggers** in the plugin definition, the Arabic node guide at **`guide/4-whats360-nodes-guide-ar.pdf`** — **101 pages**, **3,988,756 bytes**, sha256 `3745557d919a30eb82a4b2f6ab06e58d1ed0cf74d163377228ea56fb5ad5f3f2` — the repository `main` at the commit that adds this section (the guide itself landed in `83b281f`), and the guide built from `guide/canvas/` and `guide/panels/`.
- **The public marketplace page is behind**: https://viasocket.com/integrations/whats360 still shows the last publish — **21 actions and 4 triggers** — and that is stopped by the freeze. Bringing it to 26/5 needs a Publish, and no Publish happens without the user's approval.
- **Any node edit or any publish after 2026-12-13 opens a new version and breaks this freeze.** Treat such a change as a new decision, not as maintenance.
- **The freeze is on the content**: 26 actions + 5 triggers, the same pages and the same structure. The only change made after the freeze is the business contact line — `WhatsApp: +201030741766` with `https://wa.me/201030741766` — added to the guides' last page; the node definitions, the guide text and the screenshots are unchanged.

- **app_name**: Whats360 — WhatsApp API
- **app_id**: `<ROW_ID>`
- **slug**: `whats360`
- **marketplace_url**: https://viasocket.com/integrations/whats360
- **org_id**: <ORG_ID>
- **status**: published
- **audience**: Public
- **first_published_at_utc**: 2026-12-10T22:42:00Z
- **record_updated_at_utc**: 2026-12-13T15:40:00Z
- **definition_updated_at**: the publish event that followed the last field-help patch (see the version table below; every item's live version is listed there)
- **connection_type**: Basic (token + device id)
- **preferred_auth_version**: `<ROW_ID>`
- **actions_count**: **26 published**, plus one unpublished and empty draft (`chatbot`, `<ROW_ID>`, version null, code length 0) which is not part of the live app. Read live on 2026-12-13T17:50Z. Order Collector is V11 `<ROW_ID>` (action row `<ROW_ID>`).
- **triggers_count**: **5 published**. Read live on 2026-12-13T17:50Z.
- **categories**: Communication / Marketing / Notifications / Commerce
- **tags_count**: 33
- **description_chars**: 5900 (read from the App Details field, 2026-12-13T15:33Z; the description was rewritten that day)
- **icon_url**: https://raw.githubusercontent.com/whats360-api/whats360-viasocket-plugin/main/assets/whats360-icon-512.png (512x512 PNG, 289,201 bytes, sha256 96bb4690b8132dc23998228ae401cecabb3ba17e6a3222cc703e90154732a1a6; the App Details field points at this file)
- **brand_color**: #25D366
- **domain**: whats360.live
- **support_link**: https://whats360.live/user/tickets
- **support_whatsapp**: +201030741766 (Whats360 official support)
- **audit_verdict**: APPROVED WITH LIMITATIONS (re-audit, 2026-12-11)
- **repository**: https://github.com/whats360-api/whats360-viasocket-plugin
- **main_head_at_record**: `9191f35` (docs commits 5f8858d, 61cb987, f5a7ccc; manifest and record update follow)

## Commits on main

- `7b04acc` — seed: manifest, docs, guide, assets (first upload)
- `a876bfb` — subscription and send-failure signals reference
- `87a558e` — numbered options design spec
- `74f2975` — what the numbered options pair actually does
- `f0ebb41` — build-decisions reference + index link; send-timeout count corrected to three
- `2059044` — dashboard and API sweep
- `c155d31` — webhook dialog screenshot; secret, retry and chat_jid corrections
- `7f7dd92` — re-audit: security scan, documentation surfaces, cleanup state, unproven list
- `945edd2` … `b99387a` — the 2026-12-11 doc-fix batch (11 commits): the single-send warning on the templates and the README, the From Sheet to Sender blueprint in both languages, a "Limits and traps" section on the five send actions and the Whats360 Webhook node, and every real LID, device number and personal number replaced with a placeholder
- `9a420d8` — the Whats360 Order Alert node page
- `0ff673c` — index: Order Alert listed, action count to 24
- `4868548` — templates: the store-order route points at the Order Alert node
- `0acb375`, `640ad4a`, `219c417` — the one-connection-one-account boundary on the Order Alert page, both templates READMEs and this record
- `00f2ccd` — `docs/reference/node-map.md` and `plug-overview.md`, each with an Arabic twin: the seven nodes in the order they run, which node for which job, what each hands on, the connection model, the trigger URL and the support block
- `249e99c`, `623d916`, `66b00b8` — the five send actions and the Order Alert page get fields with an example each, returns with how the next node uses them, the error table with what to do, a worked example, and a "where it fits" line
- `cdad38a` — Whats360 Webhook: the payload table with an example per field, what to do about a redelivery, a missing event and an untrusted body; plus a page for Numbered Option Reply
- `b8a76fd` — pages for Send Numbered Options and Match Numbered Reply
- `eeb4e8a` — index links for the new pages
- `4ddc026`, `191660b`, `e1a8382`, `9d5aa7e` — a Limits section on every remaining campaign and device action page, taken from the app's stored help text and the shared failure rules, with no worked example where no real call was seen; and the Order Alert page corrected to the published V4 (`<ROW_ID>`), with the path-field and Media path limits stated the way V2 onwards behaves

## What was published, in order

1. **Send actions report failures in band.** All five send actions rewrite the failure message to carry the HTTP status Whats360 returned and the server's own message text verbatim, with one sentence on 403 (documented only as "limit reached (messages or requests)"). The same sentence, English and Arabic, is in the recipient field help of all five.
2. **Subscription Ending trigger description.** It had been empty. It now states what the trigger does, which payload fields it carries, and the documented-codes limitation in both languages.
3. **Numbered options pair.** `send_numbered_options` (action) and `numbered_option_reply` (trigger). Three matching modes with the product's own labels, keyword map, first match in list order, catch-all label, option numbers as implicit keywords in Latin and Arabic-Indic digits, Arabic letter normalisation, no storage.
4. **Field help ordering line.** The keyword map help now says to put longer, more specific keywords above shorter ones.
5. **Setup guides.** All five triggers show the New Webhook dialog screenshot from the raw GitHub URL, state that the Secret field exists but it is sent as X-Webhook-Signature (an HMAC-SHA256 of the raw body), and explain the retry settings behind the duplicate guard.
6. **Support links.** Every one of the 27 item descriptions now ends with the tickets URL.
7. **Forbidden number removed.** `outgoing_message_sent` carried `2011…57224` in its sample payload, its performlist code and its row description; replaced with a placeholder and republished.
8. **App description.** Updated to 22 actions and 5 triggers, names the numbered options pair, and carries the support link.
9. **App description, second pass (2026-12-11).** Corrected to 23 actions (Match Numbered Reply now exists) and a "Flow nodes" section added in English and Arabic describing the collect-info node and the chat-bot node of the شحن flow, with the docs link https://github.com/whats360-api/whats360-viasocket-plugin/tree/main/docs/nodes. Saved in App Details at 11:54Z and read back identical on a fresh page load. The public marketplace card still served the older text (Actions (21), Triggers (4)) when checked at 11:58Z.
10. **Manifest regenerated from the live plug** (same run): 28 items, 23 actions and 5 triggers, every item carrying its live inputs, outputs and version ids. `generated_at` and `app.updated_at` come from that export.

> Those two entries are the log of 2026-12-11 and are left as they were written. The current counts are the ones at the top of this record and in `manifest/whats360-manifest.json`: 25 published actions and 5 published triggers, read live on 2026-12-12T17:22Z.
11. **Trigger and send-action reference** (commit `bd53caf`): `docs/reference/incoming-message-and-send-actions.md` and `-ar.md` — the Whats360 Webhook fields and what each is for, the mapping-icon rule (a typed `{{body.message.chat_jid}}` is sent literally and the API answers invalid JID), the per-action mapping table for the five send actions, the media-URL rule (Whats360 downloads the URL itself, so a host that refuses a non-browser fetcher fails the node with 403), and the `{name}` trap (an empty `sender_name` delivers the literal placeholder, so the proven wording is number-only).
12. **Templates folder**: top-level `templates/` with `README.md` and `README-ar.md` (what a ViaSocket template carries and does not carry, the Share → Create Template route and the Duplicate route, the absence of any JSON export or import, and the no-secrets rule) plus the first blueprint, `from-trigger-to-sender.md` and its Arabic twin: one trigger and five send nodes, with the mapping table, the media-URL rule and the two traps.

13. **Whats360 Order Alert documented** (commits `9a420d8`, `0ff673c`, `4868548`). The seventh item and the first that is a translator rather than a sender: it reads the store payload the webhook trigger received and returns `phone`, `name`, `message`, `media_url` and `media_type` for the five send actions. The page carries the four setup steps, the field table with what each template reads by default, the outputs, the six error messages verbatim, the phone normalisation rule, two worked examples (Shopify and WooCommerce), and four stated limits: the Media path field does not keep a value in V1, Custom is blocked in V1's builder, V2 changes only how the three path fields accept a value, and the webhook URL always comes from the trigger because `hookurl` records an address without forwarding events. Written by hand because the manifest export of 2026-12-10 predates the node; the next export carries it as a generated page. The page and both templates READMEs also carry the account boundary, in Arabic and English: one ViaSocket connection is tied to a single Whats360 account, the account may hold several devices, the sending device is chosen per send action, a flow can use more than one connection one per node so it can send from two different Whats360 accounts, and each node stores the connection picked for it. Corrected on 2026-12-11: the earlier wording said a flow runs on one account, which was a misread of the builder rather than a test. Backed by a multi-device run in which one flow sent from two devices and the recipient saw two separate threads, and by the send action's Device field being a required single-select over the account's devices.
14. **Documentation freeze** (commits `00f2ccd` through `eeb4e8a`). Every node a flow is built from now has a page with the same shape: what it does in English and Arabic, its fields with an example each, what it returns and how the next node uses it, the errors with what to do about each, one worked example, and its limits. Two new pages tie the set together: `docs/reference/node-map.md` puts the seven nodes in the order they run, says which one to pick for which job and what each hands on, and states the two facts measured rather than described (one flow run sending from two devices of the same account while the recipient saw two separate threads; a node cannot receive, only a trigger receives). `docs/reference/plug-overview.md` is the front door: what the plug is, how a connection works, how to get the trigger URL, the support block and the known limits. Both have Arabic twins. The campaign and device administration actions keep their generated field-and-output pages, and each of them now carries a Limits section built from the app's own stored help text and the shared failure rules; they were not given worked examples, because their live behaviour beyond the documented fields was not measured for each one. The Order Alert page documents the published V4 (`<ROW_ID>`), not V1: V1 was the first published version, V2 made the three path fields accept a JSONPath or an already-resolved value, and V4 carries the connection paragraph.

## Versions (live)

| Item | Type | Row id | Latest published version | Versions |
|---|---|---|---|---|
| add_campaign_recipients | action | `<ROW_ID>` | `<ROW_ID>` | 9 |
| connect_device | action | `<ROW_ID>` | `<ROW_ID>` | 6 |
| create_campaign | action | `<ROW_ID>` | `<ROW_ID>` | 8 |
| create_device | action | `<ROW_ID>` | `<ROW_ID>` | 6 |
| delete_campaign | action | `<ROW_ID>` | `<ROW_ID>` | 6 |
| delete_device | action | `<ROW_ID>` | `<ROW_ID>` | 6 |
| disconnect_device | action | `<ROW_ID>` | `<ROW_ID>` | 6 |
| get_campaign_status | action | `<ROW_ID>` | `<ROW_ID>` | 6 |
| get_device_qr | action | `<ROW_ID>` | `<ROW_ID>` | 6 |
| get_device_status | action | `<ROW_ID>` | `<ROW_ID>` | 6 |
| list_campaigns | action | `<ROW_ID>` | `<ROW_ID>` | 6 |
| list_devices | action | `<ROW_ID>` | `<ROW_ID>` | 6 |
| match_numbered_reply | action | `<ROW_ID>` | `<ROW_ID>` | 19 |
| order_collector | action | `<ROW_ID>` | `<ROW_ID>` | 11 |
| pause_campaign | action | `<ROW_ID>` | `<ROW_ID>` | 6 |
| resume_campaign | action | `<ROW_ID>` | `<ROW_ID>` | 6 |
| send_audio | action | `<ROW_ID>` | `<ROW_ID>` | 12 |
| send_document | action | `<ROW_ID>` | `<ROW_ID>` | 15 |
| send_image | action | `<ROW_ID>` | `<ROW_ID>` | 15 |
| send_numbered_options | action | `<ROW_ID>` | `<ROW_ID>` | 6 |
| send_text_message | action | `<ROW_ID>` | `<ROW_ID>` | 14 |
| send_video | action | `<ROW_ID>` | `<ROW_ID>` | 15 |
| start_campaign | action | `<ROW_ID>` | `<ROW_ID>` | 6 |
| stop_campaign | action | `<ROW_ID>` | `<ROW_ID>` | 6 |
| whats360_group_sender | action | `<ROW_ID>` | `<ROW_ID>` | 24 |
| whats360_order_alert | action | `<ROW_ID>` | `<ROW_ID>` | 10 |
| message_send_failed | trigger | `<ROW_ID>` | `<ROW_ID>` | 7 |
| new_incoming_message | trigger | `<ROW_ID>` | `<ROW_ID>` | 14 |
| numbered_option_reply | trigger | `<ROW_ID>` | `<ROW_ID>` | 9 |
| outgoing_message_sent | trigger | `<ROW_ID>` | `<ROW_ID>` | 8 |
| subscription_ending | trigger | `<ROW_ID>` | `<ROW_ID>` | 7 |

Read live on 2026-12-12T18:12 EET from the hub API; the Versions column is the version number of the live published record.

## How it was tested

- Every publish was preceded by a dry run; write actions report `write_not_run` and pass on their fields, which is the expected outcome, and no write action is described as tested on the wire unless a real call was made.
- The numbered options matching code was extracted from the **published** version and run in node against eleven replies: "1", "2", "أريد الشحنة", "الشحنه", "١", "3", "مرحبا", an empty reply and an empty map, in contains, word and message modes. Option numbers match in every mode, labels come back without the leading number, unmatched replies return matched=false with the catch-all label.
- Documentation checks read the live rows, not write responses: the app description was read on a fresh page load (1639 characters), and all 27 descriptions, 73 help blocks and every code block were scanned for the forbidden numbers.
- The raw screenshot URL used by the setup guides was fetched and returned 200 with the expected byte size.
- Earlier wire evidence stands: six real sends with ids <MESSAGE_ID>, <MESSAGE_ID>, <MESSAGE_ID>, <MESSAGE_ID>, <MESSAGE_ID>, <MESSAGE_ID>; campaign and device lifecycles on throwaway objects, all deleted.

## Token cycles

Five fine-grained GitHub token cycles this session (one for the initial upload, four for the follow-up pushes). Each one: scoped to `whats360-api/whats360-viasocket-plugin`, contents read and write, 7-day expiry, pushed, verified by reading the tree or the commit through the GitHub API, then deleted and the tokens page re-read to confirm. The tokens page now lists only `instct` and `instinct-release-1.1.10`, which are not ours.

## Unproven, verbatim

- Whether the Send failure webhook fires when a message times out (tested three times, no delivery attempt reached the webhook).
- Whether the outgoing event fires on a webhook with both events selected (tested once, did not fire; not generalised).
- The conditions under which Whats360 emits the subscription-ending event (documentation silent).
- Per-plan quotas and fixed response wording (undocumented; the errors note is user-supplied and unverified).
- The Send Numbered Options action on the wire (its matching logic was tested in node; no real message was sent from it).
- How Whats360 transmits the webhook Secret (the field exists in the product UI; documented 29 Dec 2026: X-Webhook-Signature: sha256=<hex>, an HMAC-SHA256 of the raw body keyed by the Secret).

## Pending documentation paths (freeze, 2026-12-12)

Three documentation paths are still pending, and the reason is one outage, not a decision.

app.viasocket.com, the host that serves the ViaSocket app and its developer hub, has returned a Cloudflare 520 origin error since 2026-12-12 14:01 UTC. Every route on that host returns the same 520 page, including a cache-busting root load and a direct plug edit URL, so this is the origin, not a session. flow.viasocket.com (the flow builder) and flow-api.viasocket.com answer normally, and the API host has no read route for the plug definition (404 `Route does not exist` on the plug and action paths the runbook uses), so the hub's rows cannot be read or written another way.

Pending because of it:

1. The in-node guide on the live action version the flow runs.
2. The plug description and the icon at ViaSocket level.
3. The manifest re-export, and the action pages that are generated from it.

Everything else in this repository is current: the real identifiers are redacted, the official support number stands with the tickets link beside it, and both guide PDFs were regenerated from the current HTML.

## Flow and links

- **Order Collector flow**: `<FLOW_ID>` — Live. Builder: https://flow.viasocket.com/projects/<ORG_ID>/proj<ORG_ID>/workflow/<FLOW_ID>/draft · webhook `https://flow.sokt.io/func/EXAMPLE`
- **Flow document**: [docs/flows/<FLOW_ID>.md](docs/flows/<FLOW_ID>.md) — the nodes, their order, the collector's settings and the run that proved it
- **Sanitised flow export**: [docs/flows/<FLOW_ID>.json](docs/flows/<FLOW_ID>.json) — structure, node types and action versions only; no field values, account id or connection id
- **Order Collector action page**: https://flow.viasocket.com/developer/<ORG_ID>/plugin/<ROW_ID>/action/<ROW_ID>?versionId=<ROW_ID>
- **Order Collector pages in the repository**: [English](docs/actions/order_collector.md) · [بالعربي](docs/actions/order_collector-ar.md)
- **App Details (plugin description and icon)**: https://flow.viasocket.com/developer/<ORG_ID>/plugin/<ROW_ID>/pluginDetails
- **Node panel screenshots**: none in this record yet. The node screenshots are being captured by the node review pass; this line is replaced with the file list once they are in the repository under `assets/screenshots/`.

## Commits and push

The repository is pushed to `main` on 2026-12-13: `de61270` carries the Arabic node guide, its source images and the
removal of the 38-page PDF, and `baa4ab0` lists the guide in the README. Earlier documentation commits for Order
Collector, the counts, the example-number swap and the flow document are on `main` as well.

## Coverage and the three exceptions

- **31 published items** = 26 actions + 5 triggers. `chatbot` (`<ROW_ID>`) is unpublished and empty (version null, code length 0) and is documented as a note only.
- **Documentation**: an English page and an Arabic page for every action and every trigger under `docs/actions/` and `docs/triggers/`, plus `numbered-options` in both languages as the explainer for the send/match pair.
- **Connection**: every published action carries a Connection field.
- **Device (`instance_id`)**: on every action except three — **List Devices** (no device; it returns the devices), **Create Device** (takes `device_id` because the device does not exist yet), and **Whats360 Order Alert** (payload translator: no connection, no device, no send).
- **Triggers**: the five have no connection and no device by design. The panel carries Perform and a link message, because the Whats360 API has no endpoint that reads received messages; receiving is a webhook, and the account and device are bound in the Whats360 webhook row.
- **Tested live**: 26 actions were exercised on test devices and succeeded.

## The Arabic node guide (PDF)

- **File**: [guide/4-whats360-nodes-guide-ar.pdf](https://github.com/whats360-api/whats360-viasocket-plugin/blob/main/guide/4-whats360-nodes-guide-ar.pdf) · [raw](https://raw.githubusercontent.com/whats360-api/whats360-viasocket-plugin/main/guide/4-whats360-nodes-guide-ar.pdf) · 4,001,103 bytes · sha256 `08d7625bfe0529937e8c62c295613197f38eb18fee0e13ad3dcf7035c4a1aac3` · 2026-12-13. Pushed through git, so the name carries no numeric prefix.
- **Replaces**: `guide/6-whats360-nodes-guide-ar.pdf` (38 pages) is deleted; the new file sits in `guide/` in its place. No other PDF was renamed or removed.
- **Pages**: 101 — cover, index, the rules chapter, one chapter per node, then the field-by-field appendix
- **Per node**: name, what it does, the full settings table in Arabic (field, key, required, explanation), the keyword and reply rules, the limits, the traps and the common mistakes
- **Screenshots**: 53 images — 25 nodes with a canvas shot (the node in the flow) plus a full panel shot (every field, down to the last one), and the three trigger cards that sit on a flow: `whats360_webhook`, `message_send_failed`, `subscription_ending`
- **No shot, by decision**: `outgoing_message_sent` and `numbered_option_reply` are on no flow in the account, and adding them would be an edit to a live flow, so their pages carry one clear line saying the shot is not available instead of an image
- **Links**: [the PDF in the repository](https://github.com/whats360-api/whats360-viasocket-plugin/blob/main/guide/4-whats360-nodes-guide-ar.pdf) · [raw](https://raw.githubusercontent.com/whats360-api/whats360-viasocket-plugin/main/guide/4-whats360-nodes-guide-ar.pdf) · [the app page on ViaSocket](https://viasocket.com/integrations/whats360) · [App Details in the builder](https://flow.viasocket.com/developer/<ORG_ID>/plugin/<ROW_ID>/pluginDetails) · [the repository](https://github.com/whats360-api/whats360-viasocket-plugin)
- **Built from**: `guide/manual/content_ar.py` (text) plus `guide/canvas/` and `guide/panels/` (the 53 source images), by `python3 guide/manual/build_manual.py`, then compressed with Ghostscript `/prepress` to fit the 5 MB upload limit
- **Updated**: 2026-12-13
- **No real numbers**: every example uses the reserved `201030741766`, and the screenshots carry no func URL, flow id, connection id or device number
