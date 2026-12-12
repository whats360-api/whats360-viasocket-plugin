# Group Sender: send into a group, and answer keywords

Design spec for the Group Sender action, written so it can be rebuilt on ViaSocket and reused on
Zapier, Make and n8n with the same field names.

## What it does

Sends into a WhatsApp group from a Whats360 device: text, image, video, audio or document, with an
optional mention by phone number, an optional quote prefix, optional numbered options, and optional
keyword replies to an incoming message. The keyword list under the welcome message is generated from
the same rules, one keyword per line.

## Inputs, in form order

| Field | Notes |
| --- | --- |
| Device | The Whats360 device that sends. |
| Group ID (WhatsApp group JID) | `120363000000000000@g.us`. From the group administration page, click the group name and copy the digits under it, then add `@g.us`; or map `message > chat_jid` from the Whats360 Webhook trigger, which already arrives complete. |
| Message type | text / image / video / audio / document. |
| Text or caption | The body for text, the caption for image, video and document. Audio has no caption in the API, so the text is sent as a separate message right after the audio. |
| Question (numbered options) | Optional. Fill it with Options and the node sends one numbered text message instead of the text or caption. |
| Options (one per line) | Optional. Numbered in the order written. |
| Media URL | A direct public link. Accepted endings: image jpg, png, webp; file pdf; audio mp3; video mp4. |
| Mention (phone number) | A real phone number only, e.g. 201234567890. A LID does not resolve and @all is plain text. |
| Quote (earlier message text) | Folded in as a `>` line then a blank line. It looks quoted but it is not a real WhatsApp reply. |
| Keyword replies | One rule per line, see the grammar below. |
| Append keyword list | no or yes. With yes, the keyword list appears under the welcome message, one keyword per line, and the full reply is sent when the customer types the keyword. |
| Contact name / Contact phone / Incoming message | The values that {name}, {phone} and {message} stand for. |

## Rule line grammar

`keyword(s) | mode | reply text | type | file URL`

Parts 1 to 3 are required, parts 4 and 5 optional. A comma in part 1 means several keywords share one
reply. Modes: contains (the default when part 2 is empty), word, equals, each with Arabic and English
aliases. Part 4 sets the reply type for that rule and overrides the node: text, image, file, audio,
video, and the words pdf, img, voice, mp4.

## Matching

Both the keyword and the incoming text are normalised first: tashkeel and tatweel removed, أ إ آ ٱ
unified to ا, ى to ي, ة to ه, latin lowercased, whitespace collapsed, and a leading ال stripped from
each word.

The default contains mode matches when the message contains the keyword, or when the keyword contains
a message word of three characters or more, ignoring the stop words من في على عن الى ان او لا ما هو هي يا.
A partial word inside a keyword therefore matches: keyword السلام عليكم answers سلا. Choose short
keywords with care.

## Reply types

The reply type is set per rule in part 4. When the resolved type is a file, the type is read from the
URL extension: jpg, jpeg, png and webp are an image; pdf is a document; mp3 is audio; mp4, mov, webm
and m4v are video. If the extension is not recognised and no part 4 is set, the node throws an error
naming the URL rather than guessing, and nothing is sent.

## Media limits

A direct link only. filetourl.org works for a quick test, but its free tier allows 3 uploads a day and
the links expire after 30 days, so a shop with its own hosting should use that instead. A file served
as application/octet-stream still arrives correctly as video, because Whats360 sniffs the content;
documents are the fragile case.

## Two flows, one trigger each

Replies to incoming messages need a flow with the Whats360 Webhook trigger. The periodic welcome send
needs a second flow with a Schedule trigger. One flow carries one trigger.

## Save is not publish

Save writes a draft. Press Publish after saving; the Publish button appears once the flow is live
again. Without it the flow keeps running the old version.

## Timing

The first reply after a flow goes live can take up to about 30 seconds; later ones are faster.

## What this node does not do

No group list and no group management. No real WhatsApp reply to a specific message; the quote is text
only. No mention from a LID. No native audio caption. No group history and no reading group messages.
