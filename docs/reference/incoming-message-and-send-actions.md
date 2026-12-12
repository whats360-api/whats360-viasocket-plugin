# The Whats360 Webhook trigger and the five send actions

How the Whats360 Webhook's fields reach the send actions: which field is mapped where, how binding works,
and what breaks. Arabic version: [incoming-message-and-send-actions-ar.md](incoming-message-and-send-actions-ar.md).

**Where each thing lives.** [field-reference.md](field-reference.md) owns the per-field
descriptions: every input of every action and trigger, its label, its key, whether it is required,
and what it is for. The generated item pages own inputs and outputs
([Whats360 Webhook](../triggers/new_incoming_message.md),
[Send Text Message](../actions/send_text_message.md), [Send Image](../actions/send_image.md),
[Send Video](../actions/send_video.md), [Send Audio](../actions/send_audio.md),
[Send Document](../actions/send_document.md)). This page owns the flow level: the Whats360 Webhook's output
fields as a mapping source, the mapping rule, the media-URL rule and the two traps.

<!-- hand-added warning, keep it if this page is regenerated -->
> ⚠️ إرسال فردي: رقم واحد ورسالة واحدة. ممنوع تستخدمها لقايمة مستلمين، لأنها بتبعت ورا بعضها من غير فواصل. للإرسال الجماعي استخدم نود الحملات.
>
> ⚠️ Single send only: one recipient, one message. Do not use with a recipient list, sends fire back to back with no spacing. Use the campaign action for bulk sends.

---

## 1) the Whats360 Webhook's output fields, as mapping sources

Whats360 Webhook adds nothing and renames nothing. It exposes the webhook POST from Whats360 as `body`,
and the POST's HTTP headers as `headers`. The field reference covers action inputs, not these
outputs, so they are listed here — only the ones a reply flow actually maps.

| Field | Example from a real inbound | Use when mapping |
|-------|-----------------------------|------------------|
| `body.message.chat_jid` | `201234567890@s.whatsapp.net` | The reply target: in a 1:1 chat this is the sender; in a group it is the group id, ending `@g.us` |
| `body.message.is_group` | `false` | `true` for a group message, `false` for a direct chat |
| `body.message.sender_name` | `Whats360.live` | The sender's own WhatsApp name; may be an empty string (section 5) |
| `body.message.content` | `هللل` | The incoming text |
| `body.message.type` | `text` | `text`, `image`, `video`, `audio`, `document` — for branching |
| `body.message.id` | `A5807E29D9FF29CDF82E369038FCF3E5` | The provider message id, for logs and the duplicate guard |
| `body.message.media_url`, `body.message.media_mime` | `""` or a URL / `image/jpeg` | Media on the incoming message |
| `body.message.sender_jid` | `<lid>@lid` | **Not a reply address** — a LID, not a phone number |
| `body.phone` | `201234567890` | **The receiving device's own number**, not the sender's |

Two consequences decide most flows: the reply goes to `chat_jid`, and `sender_jid` cannot be used as
a recipient.

A group message has the same shape. `body.message.is_group` is `true`, `body.message.chat_jid` is the
group id ending in `@g.us`, and `body.message.sender_jid` is a `@lid` with `sender_name` beside it: **no
phone number for the sender arrives with a group message.** Mentions are not supported by the send
actions (no field, no API parameter), and a send into a group has not been verified against the API.
The trigger page carries the evidence: [../triggers/new_incoming_message.md](../triggers/new_incoming_message.md#group-messages--رسائل-الجروبات).

---

## 2) How a variable is bound (and what does not work)

Action fields take a value **verbatim**. Typing the template syntax into the field sends it as text:

```
Recipient: {{body.message.chat_jid}}
→ {"message":"invalid JID: unexpected number of dots in JID","status":500,"code":"ERR_BAD_RESPONSE"}
```

A variable binds only through the field's own **mapping icon**:

1. Click the small icon at the bottom-right inside the field.
2. Hover Whats360 Webhook step name (`New_Incoming_Message`).
3. Hover `message`.
4. Click the field you want (`chat_jid`, `sender_name`, …).

Two editor quirks worth knowing:

- After a successful save the panel can still show `Unsaved Changes` and `This field can't be empty`.
  Re-open the node: if it says `Modified`, the save took.
- The flow only serves Live traffic after **Publish → Publish** in the confirm dialog. A saved but
  unpublished mapping keeps running the previous version.

---

## 3) Per-action mapping

Mapping only — what each field is for is in [field-reference.md](field-reference.md).

| Action | Field | Map from |
|--------|-------|----------|
| Send Text Message | Recipient | `body.message.chat_jid` |
| Send Text Message | Message | static text, may contain `{name}` and `{phone}` |
| Send Text Message | Contact name | `body.message.sender_name` |
| Send Text Message | Contact number | `body.message.chat_jid` |
| Send Image | Recipient | `body.message.chat_jid` |
| Send Image | Image URL | a public URL (section 4) |
| Send Video | Recipient | `body.message.chat_jid` |
| Send Video | Video URL | a public URL (section 4) |
| Send Audio | Recipient | `body.message.chat_jid` |
| Send Audio | Audio URL | a public URL (section 4) |
| Send Document | Recipient | `body.message.chat_jid` |
| Send Document | Document URL | a public URL (section 4) |

Contact name and Contact number are optional fields: add them with their button before mapping.

---

## 4) Media URL: the API fetches the URL, so the host must allow it

The node passes the URL to Whats360, which downloads the file itself. A host that refuses a
non-browser fetcher fails the node even though the same URL opens fine in a browser:

```
{"message":"download failed with status 403","status":400,"code":"ERR_BAD_REQUEST"}
```

Observed with `upload.wikimedia.org` and `www.w3schools.com`. Hosts that worked in the same tests:
`raw.githubusercontent.com` (image), `test-videos.co.uk` (video), `download.samplelib.com` (audio),
`www.w3.org` (pdf). Check a new URL with a plain command-line fetch, not a browser, before you put it
in a node. On success the media actions return `media_url`, `media_mime`, `media_size`,
`media_available`, `media_name` (documents) and `media_duration` (audio), plus `id`, `chat_jid`,
`sender_jid`, `type` and `timestamp`.

---

## 5) The two traps

**`{name}` reaches the customer when the name is empty.** `body.message.sender_name` can be an empty
string, and the send node does not substitute an empty value, so the placeholder itself is delivered:

```
أهلاً {name}، تم استلام رسالتك من الرقم 201234567890@s.whatsapp.net
```

Keep customer-facing text number-only unless a name is guaranteed; the wording proven live is
`أهلاً بك، تم استلام رسالتك من الرقم {phone}`.

**`{phone}` renders a JID.** It is filled from `chat_jid`, so it arrives as
`201234567890@s.whatsapp.net`, which is not customer-facing. The clean fix is a trigger-level
`sender_number` field carrying digits only.

---

## 6) Worked example (as delivered)

Flow: Whats360 Webhook → five send nodes, every recipient mapped from `body.message.chat_jid`.

| Action | Result |
|--------|--------|
| Send Text Message | id `3EB00A82F4B182828DDD5A`, text `أهلاً أحمد، تم استلام رسالتك من الرقم 201234567890@s.whatsapp.net` (name from `sender_name`, number in JID form) |
| Send Image | id `3EB087F31089DA80576B58`, `image/png`, 8991 bytes |
| Send Video | id `3EB06EDA7AFF5E0EA6C3C6`, `video/mp4`, 991017 bytes |
| Send Audio | id `3EB019DD327E691B2F9D86`, `audio/ogg; codecs=opus`, 29372 bytes, 7 s |
| Send Document | id `3EB0DCDD3C5C996A4B4004`, `dummy.pdf`, `application/pdf`, 13264 bytes |

With a contact whose `sender_name` was empty, the same flow delivered the literal `{name}`, which is
why the published wording is number-only.
