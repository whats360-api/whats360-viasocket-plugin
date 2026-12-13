# Live builder panel captures (flow.viasocket.com)

Raw text of each Whats360 node panel, read from the live ViaSocket flow builder on
2026-12-12 with the node opened and its optional fields expanded. These files are the
evidence behind the Arabic manual: every field listed in the manual is checked against
one of these panels or against `manifest/whats360-manifest.json`.

| File | Node (builder label) | Manifest key | Panel fields visible live |
| --- | --- | --- | --- |
| `send_video.txt` | Send Video | `send_video` | Device, Recipient, Video URL, Caption, Contact name, Contact number, Quote Reference |
| `n_document.txt` | Send Document | `send_document` | Device, Recipient, Document URL, Caption, Contact name, Contact number, Quote Reference |
| `n_numopt.txt` | Send Numbered Options | `send_numbered_options` | Device, Recipient, Question, Options, Minimum delay (seconds), Maximum delay (seconds) |
| `order_alert.txt` | Whats360 Order Alert | (order alert action) | Template, Source data, Phone path, Name path, Message, Media path, Country code |
| `n_group2.txt` | Group Sender | `whats360_group_sender` | Device, Group ID, Message type, Text/caption, Media URL, Mention, Quote, Quote the reply, Keyword replies, Append keyword list, Reply type, Reply file URL, Contact name, Contact phone, Incoming message, incoming_jid, is_from_me, source |
| `chatbot.txt` | Chatbot | `match_numbered_reply` | Device, Chat jid, Incoming message **only** (see note) |
| `numreply.txt` | Numbered Option Reply | `numbered_option_reply` | Keyword map, Matching mode, Catch-all label (trigger) |

## Note on the Chatbot panel

The live Chatbot panel renders three inputs (Device, Chat jid, Incoming message) and then
prints the remaining field labels as plain text inside the description block:
`Keyword replies, Default reply type, Default reply file URL, Text or caption, Message type,
Media URL, Question above the list, Options, Append keyword list, Contact name, Contact phone,
Quote, Quote the reply, Node guide, From me, Is group, Source`.

The manifest defines 16 inputs for `match_numbered_reply`, so those reply fields exist in the
action definition but have no visible input control in the builder panel. That is a real gap
between the manifest and the UI, and it is recorded in `coverage-matrix.csv`.

## Redaction

Placeholder values only. Phone numbers are the manifest placeholders (`201234567890`), the
group id is `120363000000000000@g.us`, and the connection id is shown by the builder itself
in masked form. No token, key or real identifier is stored here.
