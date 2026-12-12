# Flow exports

Sanitised JSON exports of live Whats360 flows on viaSocket (project `proj20642`). Each file was read from the flow API and cleaned before it was committed: phone numbers, JIDs, device ids, auth/connection ids, the platform user id, webhook URLs, shop addresses and numeric samples are placeholders (`<PHONE>`, `<GROUP_ID>`, `<DEVICE_ID>`, `<AUTH_ID>`, `<USER_ID>`, `<WEBHOOK_URL>`, `<ADDRESS>`, `<NUMBER>`, `<TIMESTAMP>`). Block `metaData` keeps only the chosen action, its version and its selected values; the plug definition it caches (source code, input schema, help) is not part of the flow.

| file | flow id | title | nodes | description chars | read at |
|---|---|---|---|---|---|
| `scri15IyUqlY.json` | `scri15IyUqlY` | Chatbot 011 v2 | 1 | 2296 | 2026-12-12T18:01:24.440Z |
| `scri426dppHd.json` | `scri426dppHd` | Chatbot 362 DM guarded test | 1 | 1897 | 2026-12-12T16:11:40.040Z |
| `scriAYa7mFhm.json` | `scriAYa7mFhm` | WhatsApp order alert with media replies | 7 | 57 | 2026-12-12T16:11:42.358Z |
| `scriOOmq6Z8o.json` | `scriOOmq6Z8o` | Blueprint - Three Nodes | 4 | 0 | 2026-12-12T16:11:44.660Z |
| `scrigTYu10vT.json` | `scrigTYu10vT` | (no title) | 25 | 0 | 2026-12-12T16:11:43.147Z |
| `scrioLKrVtQs.json` | `scrioLKrVtQs` | Group Sender keyword reply test | 1 | 47 | 2026-12-12T16:11:41.347Z |
| `scripp5DAWI7.json` | `scripp5DAWI7` | From Trigger to Sender | 6 | 64 | 2026-12-12T16:11:46.117Z |
| `scripzwldHF2.json` | `scripzwldHF2` | Blueprint - Three Nodes | 4 | 0 | 2026-12-12T16:11:45.385Z |

Each flow also has a document next to its export (`<flow id>.md`), in Arabic, with what the flow does, its trigger, its connection and device, its nodes in order with the version each is pinned to, and its limits. The same text is stored in that flow's description field on viaSocket (`metadata.description`), written through `PUT /projects/proj20642/scripts/<flow id>` with a body of `{"description": "..."}` and read back with `GET /projects/proj20642/scripts/<flow id>?type=flow`. The builder shows it in the "Purpose of this flow" box. The repo copy of a document replaces that flow's own webhook URL with `<WEBHOOK_URL>`; the copy stored on the flow keeps it, because that flow is the owner's own.
