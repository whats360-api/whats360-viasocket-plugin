# Group Sender

- key: `whats360_group_sender`
- type: action (CREATE / Send)
- version: V2 (version row `rowz0d6i7sh5`, action row `rowq7a4i4y6x`)

## What it does

Sends into a WhatsApp group from a Whats360 device: text, image, video, audio or document, with an optional mention by phone number, an optional quote prefix, and optional keyword replies that answer an incoming group message.

It calls the same public endpoints the single send actions use, chosen by Message type: `/api/v1/send-text`, `/api/v1/send-image`, `/api/v1/send-video`, `/api/v1/send-audio`, `/api/v1/send-doc`, always with the group JID as `jid`.

يبعت رسالة جوه جروب واتساب من جهاز Whats360: نص أو صورة أو فيديو أو صوت أو مستند، مع اختياري منشن برقم، واقتباس كنص، وردود بكلمات مفتاحية على رسالة واردة.

## Fields

| key | label | type | required |
|---|---|---|---|
| `instance_id` | Device | dropdown | yes |
| `jid` | Group ID (WhatsApp group JID) | string | yes |
| `message_type` | Message type (text/image/video/audio/document) | dropdown | yes |
| `message` | Text or caption | string | no |
| `media_url` | Media URL | string | for the four media types |
| `mention` | Mention (phone number) | string | no |
| `quote` | Quote (earlier message text) | string | no |
| `keyword_replies` | Keyword replies | string | no |
| `contact_name` | Contact name (`{name}`) | string | no |
| `contact_phone` | Contact phone (`{phone}`) | string | no |
| `incoming_message` | Incoming message (`{message}`) | string | needed for keyword replies |

## Where the Group ID comes from

Two ways, both checked in the product:

1. In Whats360 open **إدارة المجموعات**, click the group. The group's id is shown under its name as digits, for example `120363432307686626`. Add `@g.us` and that is the value.
2. Map `message > chat_jid` from the Whats360 Webhook trigger. When the message came from a group, that value already arrives as the full id ending `@g.us`.

The invite link panel shows a `chat.whatsapp.com` link, not the JID. The group list shows only the name and member count.

## Keyword replies

One rule per line: `keyword | mode | reply`.

| mode token | meaning |
|---|---|
| `يساوي` (also `=`, `equals`, `exact`) | the whole message must equal the keyword |
| `كلمة` (also `word`) | the keyword as a standalone word; **default** when the mode is left out |
| `جزء` (also `contains`, `anywhere`) | the keyword anywhere inside the sentence |

Examples:

```
سعر | كلمة | السعر في الرسالة اللي تحت
مساعدة | يساوي | اكتب كلمة مساعدة لو محتاج مساعدة
خصم | جزء | فيه خصم 10% النهاردة
```

Placeholders inside a reply: `{name}` from Contact name, `{phone}` from Contact phone, `{group}` the group id, `{message}` the incoming text. Placeholders with no value are left as they are, so a reply never shows an empty gap where a name should be.

When a rule matches, the reply is sent **instead of** Text or caption. When nothing matches, the node does what it normally does: sends Text or caption. Rules can be typed or mapped from a sheet column into the same field.

Matching is case-insensitive, whole-word mode splits on anything that is not a letter or a digit, which is why it works on Arabic without relying on `\b`.

*How we know:* two live runs through the published node. With the rule `السعر | كلمة | سعر المنتج موجود في الرسالة اللي تحت: {message}` and incoming text `عايز اعرف السعر`, the reply went out as `سعر المنتج موجود في الرسالة اللي تحت: عايز اعرف السعر`. With `مساعدة | يساوي | اكتب كلمة مساعدة لو محتاج مساعدة يا {name}` and incoming `مساعدة`, the reply resolved `{name}` to `Ahmed`. An incoming `كلام عادي` matched nothing and the typed message was sent instead.

## Mention

A real phone number in international form, folded into the text as `@number`. Whats360 resolves it and returns a `mentions` array in the response.

- Mention by number: `@201030741766` returned `mentions: [{"jid":"201030741766@s.whatsapp.net","display_name":"Whats360.live","phone":"201030741766"}]`.
- Mention by LID: `@211883739074807` returned `mentions: [{"jid":"211883739074807@s.whatsapp.net","display_name":"+211883739074807",...}]` - the LID treated as a phone number, with no resolved name. A group event gives you `sender_jid` as a LID, so **a flow cannot mention the sender from the trigger alone**.
- `@all` returned **no** `mentions` array at all: it is plain text and mentions nobody.

## Quote

The quote is a text prefix, not a reply. The node folds the earlier message in as a line starting `> ` followed by a blank line, and the response returns that text verbatim, for example `"> رساله من جروب 011 عضو فيه\n\nاختبار اقتباس"`. There is no quoted-message id in the payload and the app has no reply parameter, so it renders as text, not as a WhatsApp reply bubble.

## Media

- Image, video and document take `media_url` plus the text as caption. Audio takes `media_url` only: `/api/v1/send-audio` has **no caption parameter**, so when the text field is filled for audio the node sends it as a **separate text message** right after the audio and returns both envelopes (`media` and `caption_message`).
- The file type comes from the URL's own `Content-Type` header. The endpoint accepts only `token, instance_id, jid, docurl, caption` - there is no filename or mime parameter. A PDF served as `application/pdf` arrived with `media_mime: "application/pdf"` and `media_url` ending `.pdf`; the same PDF served as `application/octet-stream` arrived as a generic file (`.bin`, `media_name` kept the filename). Host files where the server sends the right Content-Type.
- Inbound media is downloadable without auth: an inbound image payload carried `/media/whats360user/<id>.png`, and fetching `https://whats360.live/media/whats360user/<id>.png` with no token and no session returned 200, `image/png`, 141875 bytes; the inbound audio URL returned 200, `audio/ogg`, 29372 bytes, Ogg Opus.

## What this node does NOT do

- No group list and no group management: adding or removing members, group settings, invite links and join requests live in the Whats360 panel API, which needs the logged-in session, not the account API token.
- No real WhatsApp reply to a specific message. The quote is text.
- No mention of the sender from a LID, and `@all` mentions nobody.
- No native audio caption.
- No group history and no reading group messages. The trigger delivers incoming messages; this node only sends.

## Live evidence

- text `اختبار المجموعة من النود — نص` - id `3EB0954EBF4402B8376283`
- image with caption - id `3EB0126516D991F7908809`, `media_mime image/png`, `media_size 141875`
- video with caption - id `3EB0D107F6EE302145AB15`, `media_mime video/mp4`, `media_size 2848208`
- audio - id `3EB0449DABC055B4D142A2`, `media_mime "audio/ogg; codecs=opus"`, with Whats360's own `server_id 0` and warning "WhatsApp did not confirm receipt (serverID=0)"
- document, PDF served as `application/pdf` - id `3EB0EE9F969A34759FD58F`, `media_mime "application/pdf"`, `media_name dummy.pdf`
- mention `201030741766` - id `3EB07BC41D2A7F3D36F1EA`, `mentions` resolved
- quote - id `3EB067F5E039AD1AA79A9C`, prefix preserved
- audio with caption - media `3EB072235CDD60EFE7EF79` plus caption message `3EB0222813F5A3B52AD311`
- keyword replies - two matched runs, one unmatched fallback, all passed

Every group send returns `is_group: false` in the envelope even when `chat_jid` ends `@g.us`. The only signal that a send went to a group is the JID itself.
