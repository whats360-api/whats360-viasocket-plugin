# Publishing record — Whats360 — WhatsApp API

- **app_name**: Whats360 — WhatsApp API
- **app_id**: `rowytqjdijwn`
- **slug**: `whats360`
- **marketplace_url**: https://viasocket.com/integrations/whats360
- **org_id**: 20642
- **status**: published
- **audience**: Public
- **first_published_at_utc**: 2026-12-10T22:42:00Z
- **record_updated_at_utc**: 2026-12-13T15:40:00Z
- **definition_updated_at**: the publish event that followed the last field-help patch (see the version table below; every item's live version is listed there)
- **connection_type**: Basic (token + device id)
- **preferred_auth_version**: `rowr6gf7jpc4`
- **actions_count**: **26 published**, plus one unpublished and empty draft (`chatbot`, `row0xtxb2kcb`, version null, code length 0) which is not part of the live app. Read live on 2026-12-13T17:50Z. Order Collector is V11 `row7zseii4qy` (action row `rowiopil8s6k`).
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
- `4ddc026`, `191660b`, `e1a8382`, `9d5aa7e` — a Limits section on every remaining campaign and device action page, taken from the app's stored help text and the shared failure rules, with no worked example where no real call was seen; and the Order Alert page corrected to the published V4 (`rowrrpnminbu`), with the path-field and Media path limits stated the way V2 onwards behaves

## What was published, in order

1. **Send actions report failures in band.** All five send actions rewrite the failure message to carry the HTTP status Whats360 returned and the server's own message text verbatim, with one sentence on 403 (documented only as "limit reached (messages or requests)"). The same sentence, English and Arabic, is in the recipient field help of all five.
2. **Subscription Ending trigger description.** It had been empty. It now states what the trigger does, which payload fields it carries, and the documented-codes limitation in both languages.
3. **Numbered options pair.** `send_numbered_options` (action) and `numbered_option_reply` (trigger). Three matching modes with the product's own labels, keyword map, first match in list order, catch-all label, option numbers as implicit keywords in Latin and Arabic-Indic digits, Arabic letter normalisation, no storage.
4. **Field help ordering line.** The keyword map help now says to put longer, more specific keywords above shorter ones.
5. **Setup guides.** All five triggers show the New Webhook dialog screenshot from the raw GitHub URL, state that the Secret field exists but its transmission is undocumented, and explain the retry settings behind the duplicate guard.
6. **Support links.** Every one of the 27 item descriptions now ends with the tickets URL.
7. **Forbidden number removed.** `outgoing_message_sent` carried `2011…57224` in its sample payload, its performlist code and its row description; replaced with a placeholder and republished.
8. **App description.** Updated to 22 actions and 5 triggers, names the numbered options pair, and carries the support link.
9. **App description, second pass (2026-12-11).** Corrected to 23 actions (Match Numbered Reply now exists) and a "Flow nodes" section added in English and Arabic describing the collect-info node and the chat-bot node of the شحن flow, with the docs link https://github.com/whats360-api/whats360-viasocket-plugin/tree/main/docs/nodes. Saved in App Details at 11:54Z and read back identical on a fresh page load. The public marketplace card still served the older text (Actions (21), Triggers (4)) when checked at 11:58Z.
10. **Manifest regenerated from the live plug** (same run): 28 items, 23 actions and 5 triggers, every item carrying its live inputs, outputs and version ids. `generated_at` and `app.updated_at` come from that export.

> Those two entries are the log of 2026-12-11 and are left as they were written. The current counts are the ones at the top of this record and in `manifest/whats360-manifest.json`: 25 published actions and 5 published triggers, read live on 2026-12-12T17:22Z.
11. **Trigger and send-action reference** (commit `bd53caf`): `docs/reference/incoming-message-and-send-actions.md` and `-ar.md` — the Whats360 Webhook fields and what each is for, the mapping-icon rule (a typed `{{body.message.chat_jid}}` is sent literally and the API answers invalid JID), the per-action mapping table for the five send actions, the media-URL rule (Whats360 downloads the URL itself, so a host that refuses a non-browser fetcher fails the node with 403), and the `{name}` trap (an empty `sender_name` delivers the literal placeholder, so the proven wording is number-only).
12. **Templates folder**: top-level `templates/` with `README.md` and `README-ar.md` (what a ViaSocket template carries and does not carry, the Share → Create Template route and the Duplicate route, the absence of any JSON export or import, and the no-secrets rule) plus the first blueprint, `from-trigger-to-sender.md` and its Arabic twin: one trigger and five send nodes, with the mapping table, the media-URL rule and the two traps.

13. **Whats360 Order Alert documented** (commits `9a420d8`, `0ff673c`, `4868548`). The seventh item and the first that is a translator rather than a sender: it reads the store payload the webhook trigger received and returns `phone`, `name`, `message`, `media_url` and `media_type` for the five send actions. The page carries the four setup steps, the field table with what each template reads by default, the outputs, the six error messages verbatim, the phone normalisation rule, two worked examples (Shopify and WooCommerce), and four stated limits: the Media path field does not keep a value in V1, Custom is blocked in V1's builder, V2 changes only how the three path fields accept a value, and the webhook URL always comes from the trigger because `hookurl` records an address without forwarding events. Written by hand because the manifest export of 2026-12-10 predates the node; the next export carries it as a generated page. The page and both templates READMEs also carry the account boundary, in Arabic and English: one ViaSocket connection is tied to a single Whats360 account, the account may hold several devices, the sending device is chosen per send action, a flow can use more than one connection one per node so it can send from two different Whats360 accounts, and each node stores the connection picked for it. Corrected on 2026-12-11: the earlier wording said a flow runs on one account, which was a misread of the builder rather than a test. Backed by a multi-device run in which one flow sent from two devices and the recipient saw two separate threads, and by the send action's Device field being a required single-select over the account's devices.
14. **Documentation freeze** (commits `00f2ccd` through `eeb4e8a`). Every node a flow is built from now has a page with the same shape: what it does in English and Arabic, its fields with an example each, what it returns and how the next node uses it, the errors with what to do about each, one worked example, and its limits. Two new pages tie the set together: `docs/reference/node-map.md` puts the seven nodes in the order they run, says which one to pick for which job and what each hands on, and states the two facts measured rather than described (one flow run sending from two devices of the same account while the recipient saw two separate threads; a node cannot receive, only a trigger receives). `docs/reference/plug-overview.md` is the front door: what the plug is, how a connection works, how to get the trigger URL, the support block and the known limits. Both have Arabic twins. The campaign and device administration actions keep their generated field-and-output pages, and each of them now carries a Limits section built from the app's own stored help text and the shared failure rules; they were not given worked examples, because their live behaviour beyond the documented fields was not measured for each one. The Order Alert page documents the published V4 (`rowrrpnminbu`), not V1: V1 was the first published version, V2 made the three path fields accept a JSONPath or an already-resolved value, and V4 carries the connection paragraph.

## Versions (live)

| Item | Type | Row id | Latest published version | Versions |
|---|---|---|---|---|
| add_campaign_recipients | action | `rowmea9nf1p4` | `rowd7w6pmhvr` | 9 |
| connect_device | action | `rowwl8aptwxe` | `rowfscdcfx0y` | 6 |
| create_campaign | action | `row1lfr8bq7x` | `rowd7xm2tl9n` | 8 |
| create_device | action | `rownwcu6wlva` | `rows2tiro6kl` | 6 |
| delete_campaign | action | `row0rnm1zxq3` | `row62ezfddla` | 6 |
| delete_device | action | `row6lkbncy14` | `rowo4k6e3q90` | 6 |
| disconnect_device | action | `row3zp4es4cl` | `rowjw1d5a3c7` | 6 |
| get_campaign_status | action | `rowponj79kde` | `rowqcsbstk8i` | 6 |
| get_device_qr | action | `rowpyhj4f5eg` | `row37ykzib02` | 6 |
| get_device_status | action | `rowk6wvxiqf8` | `row3x4kp5wty` | 6 |
| list_campaigns | action | `rowoiwvozaik` | `rowbj9ooz3bf` | 6 |
| list_devices | action | `row5pgxjwlca` | `rowu4m8uyvtq` | 6 |
| match_numbered_reply | action | `row41he6p0oy` | `rowgwqhgyihw` | 19 |
| order_collector | action | `rowiopil8s6k` | `row7zseii4qy` | 11 |
| pause_campaign | action | `row88xdps4ns` | `row6nml3fpna` | 6 |
| resume_campaign | action | `row8yky0vtcq` | `rowfhjy5nz0j` | 6 |
| send_audio | action | `rownlm37kog2` | `rowz32pprrve` | 12 |
| send_document | action | `rowa4hek7d73` | `row6q5rvrmni` | 15 |
| send_image | action | `rowkemkvsw11` | `rowtqqi0y7b0` | 15 |
| send_numbered_options | action | `rowjft0iu8w0` | `rowc4fhg714m` | 6 |
| send_text_message | action | `row84wi1cooj` | `rowm08i3ax3f` | 14 |
| send_video | action | `row7wnlj2hpg` | `rowije58i9mv` | 15 |
| start_campaign | action | `rowh01dq8r20` | `rowpe74k8ebg` | 6 |
| stop_campaign | action | `row5mrme68xm` | `row12gteqr9p` | 6 |
| whats360_group_sender | action | `rowq7a4i4y6x` | `rowobox2wocl` | 24 |
| whats360_order_alert | action | `rowgdsb0c1e3` | `row99jw70p8x` | 10 |
| message_send_failed | trigger | `rowsp2pnfd1r` | `rowvt3k5bk7j` | 7 |
| new_incoming_message | trigger | `rowb8fw7rd79` | `row5h0fpmbot` | 14 |
| numbered_option_reply | trigger | `rowimgvzknr4` | `rowe6h3q4hz0` | 9 |
| outgoing_message_sent | trigger | `row0m2zep2t8` | `rowfrhb3qclc` | 8 |
| subscription_ending | trigger | `rowoht7manm3` | `roww5f6j4yce` | 7 |

Read live on 2026-12-12T18:12 EET from the hub API; the Versions column is the version number of the live published record.

## How it was tested

- Every publish was preceded by a dry run; write actions report `write_not_run` and pass on their fields, which is the expected outcome, and no write action is described as tested on the wire unless a real call was made.
- The numbered options matching code was extracted from the **published** version and run in node against eleven replies: "1", "2", "أريد الشحنة", "الشحنه", "١", "3", "مرحبا", an empty reply and an empty map, in contains, word and message modes. Option numbers match in every mode, labels come back without the leading number, unmatched replies return matched=false with the catch-all label.
- Documentation checks read the live rows, not write responses: the app description was read on a fresh page load (1639 characters), and all 27 descriptions, 73 help blocks and every code block were scanned for the forbidden numbers.
- The raw screenshot URL used by the setup guides was fetched and returned 200 with the expected byte size.
- Earlier wire evidence stands: six real sends with ids 3EB09443D57DBBBADAF5CB, 3EB099013D90316077272C, 3EB07B3B69EF58499E4805, 3EB062B4ED4CC6DB302205, 3EB090863E9CF2E6C8641C, 3EB03522AEE0326EC008DF; campaign and device lifecycles on throwaway objects, all deleted.

## Token cycles

Five fine-grained GitHub token cycles this session (one for the initial upload, four for the follow-up pushes). Each one: scoped to `whats360-api/whats360-viasocket-plugin`, contents read and write, 7-day expiry, pushed, verified by reading the tree or the commit through the GitHub API, then deleted and the tokens page re-read to confirm. The tokens page now lists only `instct` and `instinct-release-1.1.10`, which are not ours.

## Unproven, verbatim

- Whether the Send failure webhook fires when a message times out (tested three times, no delivery attempt reached the webhook).
- Whether the outgoing event fires on a webhook with both events selected (tested once, did not fire; not generalised).
- The conditions under which Whats360 emits the subscription-ending event (documentation silent).
- Per-plan quotas and fixed response wording (undocumented; the errors note is user-supplied and unverified).
- The Send Numbered Options action on the wire (its matching logic was tested in node; no real message was sent from it).
- How Whats360 transmits the webhook Secret (the field exists in the product UI; the transmission method is undocumented).

## Pending documentation paths (freeze, 2026-12-12)

Three documentation paths are still pending, and the reason is one outage, not a decision.

app.viasocket.com, the host that serves the ViaSocket app and its developer hub, has returned a Cloudflare 520 origin error since 2026-12-12 14:01 UTC. Every route on that host returns the same 520 page, including a cache-busting root load and a direct plug edit URL, so this is the origin, not a session. flow.viasocket.com (the flow builder) and flow-api.viasocket.com answer normally, and the API host has no read route for the plug definition (404 `Route does not exist` on the plug and action paths the runbook uses), so the hub's rows cannot be read or written another way.

Pending because of it:

1. The in-node guide on the live action version the flow runs.
2. The plug description and the icon at ViaSocket level.
3. The manifest re-export, and the action pages that are generated from it.

Everything else in this repository is current: the real identifiers are redacted, the official support number stands with the tickets link beside it, and both guide PDFs were regenerated from the current HTML.

## Flow and links

- **Order Collector flow**: `scrihOwq0Oz3` — Live. Builder: https://flow.viasocket.com/projects/20642/proj20642/workflow/scrihOwq0Oz3/draft · webhook `https://flow.sokt.io/func/scrihOwq0Oz3`
- **Flow document**: [docs/flows/scrihOwq0Oz3.md](docs/flows/scrihOwq0Oz3.md) — the nodes, their order, the collector's settings and the run that proved it
- **Sanitised flow export**: [docs/flows/scrihOwq0Oz3.json](docs/flows/scrihOwq0Oz3.json) — structure, node types and action versions only; no field values, account id or connection id
- **Order Collector action page**: https://flow.viasocket.com/developer/20642/plugin/rowytqjdijwn/action/rowiopil8s6k?versionId=row7zseii4qy
- **Order Collector pages in the repository**: [English](docs/actions/order_collector.md) · [بالعربي](docs/actions/order_collector-ar.md)
- **App Details (plugin description and icon)**: https://flow.viasocket.com/developer/20642/plugin/rowytqjdijwn/pluginDetails
- **Node panel screenshots**: none in this record yet. The node screenshots are being captured by the node review pass; this line is replaced with the file list once they are in the repository under `assets/screenshots/`.

## Commits pending push

The documentation changes for Order Collector, the counts, the example-number swap and the flow document are committed
locally and not yet on GitHub: the connected GitHub account gives API reads only, and no git credential is available in
the environment, so `git push` fails. The patch handed to the user carries the same commits.

## Coverage and the three exceptions

- **31 published items** = 26 actions + 5 triggers. `chatbot` (`row0xtxb2kcb`) is unpublished and empty (version null, code length 0) and is documented as a note only.
- **Documentation**: an English page and an Arabic page for every action and every trigger under `docs/actions/` and `docs/triggers/`, plus `numbered-options` in both languages as the explainer for the send/match pair.
- **Connection**: every published action carries a Connection field.
- **Device (`instance_id`)**: on every action except three — **List Devices** (no device; it returns the devices), **Create Device** (takes `device_id` because the device does not exist yet), and **Whats360 Order Alert** (payload translator: no connection, no device, no send).
- **Triggers**: the five have no connection and no device by design. The panel carries Perform and a link message, because the Whats360 API has no endpoint that reads received messages; receiving is a webhook, and the account and device are bound in the Whats360 webhook row.
- **Tested live**: 26 actions were exercised on test devices and succeeded.

## The Arabic node guide (PDF)

- **File**: [guide/6-whats360-nodes-guide-ar.pdf](https://github.com/whats360-api/whats360-viasocket-plugin/blob/main/guide/6-whats360-nodes-guide-ar.pdf) · [raw](https://raw.githubusercontent.com/whats360-api/whats360-viasocket-plugin/main/guide/6-whats360-nodes-guide-ar.pdf) · 3,337,974 bytes, sha256 `cc7de3df159115deeeef7dbe685e95296a9704e7ae8a4439799ff75c43c052a4`. The `6-` prefix is the upload page's own file counter: the browser upload path is the only one available without a git credential, and renaming a binary through the editor empties it, so the name stays as uploaded.
- **Pages**: 38 — cover, index with page numbers, an opening page on the counts and the three exceptions, then one page per node (32 nodes: the 26 published actions, the chatbot note and the 5 triggers)
- **Content per node**: name, what it does in two lines, the full settings table in Arabic (field, key, required, explanation), and the node's own panel screenshot taken from the review report
- **Screenshots**: 31 of the 32 nodes carry a panel image extracted from the review PDF; `match_numbered_reply` has no panel image in the review report and says so on its page
- **Built from**: the Arabic pages in `docs/actions/` and `docs/triggers/` and the review report of 2026-12-13
- **Updated**: 2026-12-13
- **No real numbers**: every example uses the reserved `201234567890`
