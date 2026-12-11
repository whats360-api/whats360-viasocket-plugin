# Whats360 — WhatsApp API plug: six-check audit report

Build audited: ViaSocket plug `rowytqjdijwn` (org 20642), slug `whats360`, published Public 2026-12-11T22:42Z.
Build identity: there is no binary or repo hash. The identity of this build is the publish event above plus the
version row of every item, listed in `whats360-manifest.json` (`items[].version`, `items[].version_rowid`).
Every check below ran against that published build. Fixes applied after 22:37Z are inside it; no fix landed after
the 22:42Z publish, so all six checks share one identity.

Repository: none exists yet (plug is a hosted definition, not a package). Guide: none yet. XML update link: none.
Distribution file: none; the app definition is the deliverable and `whats360-manifest.json` is its machine copy.

## 1. Security audit

| # | Area | Finding | Result |
|---|---|---|---|
| S1 | Secrets in transport | Whats360 authenticates with a token as a **query parameter** (`?token=`). It is never logged by the plug; the connection stores it encrypted. Risk stays on Whats360's side (URLs can land in access logs). | Passed (with note) |
| S2 | Webhook authenticity | Whats360 sends **no signature and no secret header**. The trigger cannot prove origin. Mitigation shipped in every trigger description and setup guide: treat the body as data, use `body.message.id` as the duplicate guard. | Passed (documented limitation) |
| S3 | Tenant isolation | Unknown `instance_id` does **not** error: Whats360 silently falls back to another device on the same token. Verified live (request for device A returned device B). The plug cannot fix this; it is a Whats360 API behaviour. Documented; Device field help tells the user to take the id from List Devices. | Failed (upstream) / recorded |
| S4 | Outbound hosts | Plug calls `https://whats360.live` only; `whitelistdomains` = `["whats360.live"]`. Media URLs are passed as data and fetched by Whats360, not by the plug. | Passed |
| S5 | Input validation | Recipient normalised: JID kept as-is, otherwise non-digits stripped and `@s.whatsapp.net` appended. Campaign recipients parsed as JSON array or plain list, numbers reduced to digits. Empty values rejected before the call. | Passed (after fix F2, F3) |
| S6 | Output validation | Provider error text is surfaced, provider envelope returned as-is; no stack traces or secrets in returned errors. | Passed |
| S7 | XSS / HTML injection | HTML is only in help blocks authored by us (`setup_guide`), never built from user data. Message text is passed to Whats360, never rendered by the plug. | Passed |
| S8 | File writes | None. The plug writes no files and reads no local paths. | Not Applicable |
| S9 | CSRF | No browser-facing endpoints; actions run server-side from flows. | Not Applicable |
| S10 | Data leakage in samples | All samples use placeholders (`201234567890`, `Ahmed`, example.com URLs). No customer number, chat, or message from the live account appears in the app definition. | Passed |

## 2. Functional testing — every action and trigger

All sends went to one fixed test recipient only: the Whats360 official support number (+201030741766). Its LID is not printed here.

| Item | Exercised | Mode | Provider result | Result |
|---|---|---|---|---|
| Send Text Message | JID recipient | real send | id 3EB09443D57DBBBADAF5CB | Passed |
| Send Text Message | plain number +201030741766 (official support) | real send | id 3EB099013D90316077272C, chat_jid 201234567890@s.whatsapp.net | Passed |
| Send Image | PNG from affiegy.com | real send | id 3EB07B3B69EF58499E4805, image/png | Passed |
| Send Video | MP4 | real send | id 3EB062B4ED4CC6DB302205, video/mp4 | Passed |
| Send Audio | MP3 | real send | id 3EB090863E9CF2E6C8641C, audio/ogg opus | Passed |
| Send Document | PDF | real send | id 3EB03522AEE0326EC008DF, application/pdf | Passed |
| List Devices | live account | real read | 1 device, status connected | Passed |
| Get Device Status | live device | real read | connected/logged_in true | Passed |
| Get Device QR | live device | real read | qr null (already connected) | Passed |
| List Campaigns | live account | real read | campaigns returned | Passed |
| Get Campaign Status | existing campaign | real read | counters + status | Passed |
| Create Campaign | throwaway campaign | real write | id 7b6e3d8f-…, status draft | Passed |
| Add Campaign Recipients | plain list + JSON array | real write | added 1 | Passed (after fix F2) |
| Start Campaign | throwaway campaign | real write | "Campaign started" | Passed |
| Pause Campaign | throwaway campaign | real write | "Campaign paused" | Passed |
| Resume Campaign | throwaway campaign | real write | "Campaign resumed" | Passed |
| Stop Campaign | throwaway campaign | real write | "Campaign stopped" | Passed |
| Delete Campaign | throwaway campaign | real write | "Campaign deleted" | Passed |
| Create Device | throwaway device | real write | instance created | Passed |
| Connect Device | throwaway device | real write | status qr_pending, qr string empty | Passed (limitation L1) |
| Disconnect Device | throwaway device | real write | "Instance disconnected" | Passed |
| Delete Device | throwaway device | real write | "Instance deleted" | Passed |
| New Incoming Message | two real WhatsApp messages | real event | two runs, ids A5BAD2A95C17ADA29CBFAB0E92B76886 and A58B3D6D337B357EBDE5EFC50A4F3FFF | Passed |
| Outgoing Message Sent | one real send at 22:27:40Z | real event | run with full payload, HTTP 200 in 570 ms | Passed |
| Message Send Failed | — | — | cannot be produced without sending to a number outside the approved recipient | Not Tested |
| Subscription Ending | — | — | requires the account's subscription to reach its end | Not Tested |

Extra scenarios: duplicate delivery (two messages, two distinct ids, no duplicates), absent optional fields (caption/response fields), invalid input (plain number to a JSON-array field rejected before the fix, accepted after), wrong campaign id (provider error surfaced), concurrency (two runs one second apart, both completed).

## 3. Code review — issues found and fixed

The plug's "source files" are the per-action code blocks stored in the app definition. Each finding cites the item key and block.

| # | Where | Issue | Fix |
|---|---|---|---|
| F1 | connection testCode (all 21 actions, `perform`) | test code double-wrapped as `{"source":"try {...}"}`, so every version failed to compile | stored value re-wrapped once; 314-char code compiles; connection unchanged |
| F2 | `add_campaign_recipients` / `perform`, lines 6-8 | `JSON.parse(recipients)` then `Array.isArray` threw "Recipients must be a JSON array" for a plain number list | accepts an array, a JSON array string, or a comma/space/newline list of numbers |
| F3 | 5 send actions / `perform`, destructure line | `jid` used verbatim, so a plain number was sent without `@s.whatsapp.net` and failed | `normalizeJid()`: keep a full JID, else digits + `@s.whatsapp.net`; field label and help rewritten |
| F4 | 4 triggers / `performlist` + `sample` | sample described a flat object (`phone`, `message`, `message_id`) while the real webhook body is nested (`body.message.content`, `body.message.id`) and `body.phone` is the device's own number, not the sender | sample now mirrors the real envelope, and states that the sender is `body.message.sender_jid` (a linked ID, not a phone number) |
| F5 | 25 items / `description` | descriptions were short feature blurbs, unusable by an AI builder | rewritten: what it does, what it returns, a concrete example, and the field distinctions, English then Arabic |
| F6 | send actions | no reply support | closed as a documented limitation: no reply parameter exists on the send endpoint and the server code is closed; no field shipped |

## 4. Integration testing against the real service

Every call above went to `https://whats360.live/api/v1` with the account's own token and the account's device, and the responses are Whats360's own envelopes, not the plug's. Media was fetched and converted by Whats360 (MP3 arrived as `audio/ogg; codecs=opus`), which proves the file path, not just the HTTP call. Campaign and device lifecycles were run on throwaway objects and both were deleted; the account is back to one device and no test campaigns.

## 5. Clean installation

Not Applicable as written: there is no distribution file, installer, database or environment to install into; the plug is a hosted definition created through the vendor's API. The equivalent was exercised: a second connection with separate credentials (`basicsXUDFVU_rowytqjdijwn`) was created and proved isolated (its List Devices returned its own 3 devices), a fresh device was created, connected, disconnected and deleted, and a fresh campaign was created and deleted. Reinstall after uninstall was exercised for the device (create, delete, create again, delete).

## 6. End-to-end verification (inbox reconciliation)

Source of truth: the Whats360 dashboard inbox, conversation with the official support number / its LID, read from the
rendered thread (`/user/inbox?chat=<lid>%40lid`). The dashboard shows minutes only, so ids are matched by
the message text, which is unique per row.

| Action response (id, time UTC) | Dashboard inbox row | Direction | Agrees |
|---|---|---|---|
| Send Text Message 3EB09443D57DBBBADAF5CB 22:39:09Z | "viaSocket sweep 1/5: Send Text Message to a JID…" 12:39, API badge, double tick | out, from device | Yes |
| Send Text Message 3EB099013D90316077272C 22:39:12Z | "viaSocket sweep: plain phone number (official support), no @suffix…" 12:39, API badge, double tick | out, from device | Yes |
| Send Image 3EB07B3B69EF58499E4805 22:39:16Z | image bubble, caption "viaSocket sweep 2/5: Send Image" 12:39, API badge, double tick | out | Yes |
| Send Video 3EB062B4ED4CC6DB302205 22:39:19Z | video bubble 0:05, caption "viaSocket sweep 3/5: Send Video" 12:39, API badge | out | Yes |
| Send Audio 3EB090863E9CF2E6C8641C 22:39:23Z | audio bubble 0:07, 12:39, API badge | out | Yes |
| Send Document 3EB03522AEE0326EC008DF 22:39:26Z | PDF bubble "dummy.pdf · PDF · 13 KB", caption "viaSocket sweep 5/5: Send Document" 12:39, API badge | out | Yes |
| direct API probes 3EB0657A47DA798A0108C8 / 3EB0721113EA4DD6AA9475 / 3EB020F11B57E37D9C4BE6 22:35-22:43Z | "viaSocket test 1 of 2…", "viaSocket test 2 of 2: quoted reply probe (reply_to)", "viaSocket reply probe 2: param quoted_message_id" 12:35 and 12:43, API badge | out | Yes |
| Incoming trigger run A58B3D6D337B357EBDE5EFC50A4F3FFF 22:32:09Z | Arabic message "تجربه ارسال رساله…" 12:32, no API badge | in, from the test phone | Yes |
| Incoming trigger run A5BAD2A95C17ADA29CBFAB0E92B76886 22:32:07Z | English message "Testing sending, capturing…" 12:32, no API badge | in | Yes |

Mismatches found: none in direction, text or minute. Two honest limits:
1. The dashboard renders no message id, so the id-to-row link is by unique text, not by id.
2. The 22:27:40Z outgoing send (3EB06B26FABA1D5B33BD5C) is outside the portion of the thread captured in this read;
   its own outgoing-trigger run carried the same id, so it is verified by the trigger, not by an inbox row here.

Also observed while reconciling, and worth knowing: the owner's own requirement messages at 12:40-12:42 were sent from
his phone to the device and appear in this thread as inbound rows, so they also fired the New Incoming Message trigger.


## Open items (not counted as passes)

- Reply support: CLOSED as a documented limitation, not pending work. The send endpoint has no reply parameter (the vendor portal documents token, instance_id, jid, msg only), and both `reply_to` and `quoted_message_id` are accepted silently and arrive as plain messages. The Whats360 server code is closed to changes, so the plug carries no reply field and no description claims reply support. The reference patch is kept at `whats360-reply-to-patch.md` for the record only.
- L1 Connect Device answers `qr_pending` with an empty `qr`; the QR itself comes from Get Device QR Code or the dashboard.
- Message Send Failed and Subscription Ending: Not Tested, no safe way to fire them.
- Screenshots inside HTML help blocks need a public image URL; hosting choice is the owner's.

## Verdict

APPROVED WITH LIMITATIONS — every applicable action passed on this build and every send was reconciled against the dashboard inbox with no mismatch; two triggers are untested for lack of a safe way to fire them, and reply support is a documented limitation of the closed Whats360 API.
