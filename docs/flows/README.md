# Flow exports

Sanitised JSON exports of live Whats360 flows on viaSocket (project `proj<ORG_ID>`). Each file was read from the flow API and cleaned before it was committed: phone numbers, JIDs, device ids, auth/connection ids, the platform user id, webhook URLs, shop addresses and numeric samples are placeholders (`<PHONE>`, `<GROUP_ID>`, `<DEVICE_ID>`, `<AUTH_ID>`, `<USER_ID>`, `<WEBHOOK_URL>`, `<ADDRESS>`, `<NUMBER>`, `<TIMESTAMP>`). Block `metaData` keeps only the chosen action, its version and its selected values; the plug definition it caches (source code, input schema, help) is not part of the flow.

| file | flow id | title | nodes | description chars | read at |
|---|---|---|---|---|---|
| [`chatbot-011-v2.json`](chatbot-011-v2.json) | `<FLOW_ID>` | Chatbot 011 v2 | 1 | 2296 | 2026-12-12T18:01:24.440Z |
| [`whatsapp-auto-reply.json`](whatsapp-auto-reply.json) | `<FLOW_ID>` | Chatbot 362 DM guarded test | 1 | 1897 | 2026-12-12T16:11:40.040Z |
| [`order-alert-with-media.json`](order-alert-with-media.json) | `<FLOW_ID>` | WhatsApp order alert with media replies | 7 | 57 | 2026-12-12T16:11:42.358Z |
| [`blueprint-three-nodes-a.json`](blueprint-three-nodes-a.json) | `<FLOW_ID>` | Blueprint - Three Nodes | 4 | 0 | 2026-12-12T16:11:44.660Z |
| [`all-nodes-coverage.json`](all-nodes-coverage.json) | `<FLOW_ID>` | (no title) | 25 | 0 | 2026-12-12T16:11:43.147Z |
| [`group-sender-keyword-reply.json`](group-sender-keyword-reply.json) | `<FLOW_ID>` | Group Sender keyword reply test | 1 | 47 | 2026-12-12T16:11:41.347Z |
| [`from-trigger-to-sender.json`](from-trigger-to-sender.json) | `<FLOW_ID>` | From Trigger to Sender | 6 | 64 | 2026-12-12T16:11:46.117Z |
| [`blueprint-three-nodes-import.json`](blueprint-three-nodes-import.json) | `<FLOW_ID>` | Blueprint - Three Nodes | 4 | 0 | 2026-12-12T16:11:45.385Z |

Each flow also has a document next to its export (`<slug>.md`, next to the export), in Arabic, with what the flow does, its trigger, its connection and device, its nodes in order with the version each is pinned to, and its limits. The same text is stored in that flow's description field on viaSocket (`metadata.description`), written through `PUT /projects/proj<ORG_ID>/scripts/<flow id>` with a body of `{"description": "..."}` and read back with `GET /projects/proj<ORG_ID>/scripts/<flow id>?type=flow`. The builder shows it in the "Purpose of this flow" box. The repo copy of a document replaces that flow's own webhook URL with `<WEBHOOK_URL>`; the copy stored on the flow keeps it, because that flow is the owner's own.
