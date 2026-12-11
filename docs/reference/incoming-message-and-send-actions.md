# The New Incoming Message trigger and the five send actions

How the trigger's fields reach the send actions, field by field, as verified on the live plug
(project 20642) with real WhatsApp traffic. Arabic version:
[incoming-message-and-send-actions-ar.md](incoming-message-and-send-actions-ar.md).

Item pages generated from the manifest stay the reference for inputs and outputs:
[New Incoming Message](../triggers/new_incoming_message.md),
[Send Text Message](../actions/send_text_message.md),
[Send Image](../actions/send_image.md), [Send Video](../actions/send_video.md),
[Send Audio](../actions/send_audio.md), [Send Document](../actions/send_document.md).
This page adds what a generated page cannot: which field to map where, and what breaks.

---

## 1) New Incoming Message: the fields it outputs

The trigger adds nothing and renames nothing. It exposes the webhook POST from Whats360 as `body`,
and the POST's HTTP headers as `headers`.

| Field | Example from a real inbound | What it is for | Needed for a reply? |
|-------|-----------------------------|----------------|---------------------|
| `body.message.chat_jid` | `201234567890@s.whatsapp.net` | The chat the message came from; in a 1:1 chat this is the sender | Yes — this is the reply target |
| `body.message.sender_name` | `Whats360.live` | The sender's own WhatsApp display name as Whats360 received it | Yes for a personalised reply, but it can be empty (section 5) |
| `body.message.content` | `هللل` | The message text | Only if you echo it |
| `body.message.type` | `text` | `text`, `image`, `video`, `audio`, `document` | For branching |
| `body.message.id` | `A5807E29D9FF29CDF82E369038FCF3E5` | Provider message id | Logging and the duplicate guard |
| `body.message.sender_jid` | `211883739074807@lid` | The sender as a LID (privacy id) | **Not usable as a reply address** |
| `body.message.is_from_me` | `false` | Direction flag | To skip your own messages |
| `body.message.is_group` | `false` | Group flag | For group handling |
| `body.message.media_url` | `""` or a URL | Media link when the inbound message carries media | For media handling |
| `body.message.media_mime` | `""` or `image/jpeg` | MIME type of that media | For media handling |
| `body.message.source` | `""` | Platform field, usually empty | Rarely |
| `body.message.timestamp` | `2026-12-11T14:08:21Z` | Message time, ISO 8601 | Logging |
| `body.phone` | `201234567890` | **The receiving device's own number**, not the sender's | Only to know which device received it |
| `body.instance_id` | `whats360user` | Device / instance name | Rarely |
| `body.event` | `message_incoming` | Event name | Filtering |
| `body.timestamp` | `1796998101` | Event time, epoch seconds | Logging |
| `headers.*` | `cf-ray`, `content-type`, `cf-ipcountry`, … | HTTP headers of the platform's POST | Not needed for a reply |

Two things this table settles: the reply goes to `chat_jid`, and `sender_jid` is a linked ID, not a
phone number, so it cannot be used as a recipient.

---

## 2) How a variable is bound (and what does not work)

Action fields take a value **verbatim**. Typing the template syntax into the field sends it as text:

```
Recipient: {{body.message.chat_jid}}
→ {"message":"invalid JID: unexpected number of dots in JID","status":500,"code":"ERR_BAD_RESPONSE"}
```

A variable binds only through the field's own **mapping icon**:

1. Click the small icon at the bottom-right inside the field.
2. Hover the trigger step name (`New_Incoming_Message`).
3. Hover `message`.
4. Click the field you want (`chat_jid`, `sender_name`, …).

Two editor quirks worth knowing:

- After a successful save the panel can still show `Unsaved Changes` and `This field can't be empty`.
  Re-open the node: if it says `Modified`, the save took.
- The flow only serves Live traffic after **Publish → Publish** in the confirm dialog. A saved but
  unpublished mapping keeps running the previous version.

---

## 3) Per-action mapping

Common to all five actions: **Recipient = `body.message.chat_jid`**, mapped through the icon. Pin the
node to the connection and the device you want to send from.

| Action | Field | Map from | Notes |
|--------|-------|----------|-------|
| Send Text Message | Recipient | `body.message.chat_jid` | The reply target |
| Send Text Message | Message | static text, may contain `{name}` and `{phone}` | `{name}` only when a name is guaranteed (section 5) |
| Send Text Message | Contact name | `body.message.sender_name` | Feeds `{name}` |
| Send Text Message | Contact number | `body.message.chat_jid` | Feeds `{phone}`; renders in JID form |
| Send Image | Recipient | `body.message.chat_jid` | |
| Send Image | Media URL | a public URL | The API downloads it itself (section 4) |
| Send Video | Recipient | `body.message.chat_jid` | |
| Send Video | Media URL | a public URL | Same rule |
| Send Audio | Recipient | `body.message.chat_jid` | |
| Send Audio | Media URL | a public URL | Arrives as a voice note |
| Send Document | Recipient | `body.message.chat_jid` | |
| Send Document | Media URL | a public URL | |

Contact name and Contact number are optional fields: click the button with that label to add them to
the form, then map them like any other field.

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
in a node.

On success the media actions return `media_url`, `media_mime`, `media_size`, `media_available`,
`media_name` (documents) and `media_duration` (audio), plus `id`, `chat_jid`, `sender_jid`, `type`
and `timestamp`.

---

## 5) The `{name}` trap

`body.message.sender_name` can be an empty string when the contact has no saved name. The send node
does not substitute an empty value, so the placeholder itself reaches the customer. Observed
delivered text for a contact with no name:

```
أهلاً {name}، تم استلام رسالتك من الرقم 201234567890@s.whatsapp.net
```

Two consequences:

- Never put `{name}` in customer-facing text unless a name is guaranteed. The wording that was
  proven live is number-only: `أهلاً بك، تم استلام رسالتك من الرقم {phone}`.
- `{phone}` renders `chat_jid` as it is, so it includes `@s.whatsapp.net`, which is not
  customer-facing. The clean fix is a trigger-level `sender_number` field carrying digits only.

---

## 6) Worked example (as delivered)

Flow: New Incoming Message → five send nodes, every recipient mapped from `body.message.chat_jid`.

Real inbound message, then:

| Action | Result |
|--------|--------|
| Send Text Message | id `3EB00A82F4B182828DDD5A`, text `أهلاً أحمد، تم استلام رسالتك من الرقم 201234567890@s.whatsapp.net` (name from `sender_name`, number in JID form) |
| Send Image | id `3EB087F31089DA80576B58`, `image/png`, 8991 bytes |
| Send Video | id `3EB06EDA7AFF5E0EA6C3C6`, `video/mp4`, 991017 bytes |
| Send Audio | id `3EB019DD327E691B2F9D86`, `audio/ogg; codecs=opus`, 29372 bytes, 7 s |
| Send Document | id `3EB0DCDD3C5C996A4B4004`, `dummy.pdf`, `application/pdf`, 13264 bytes |

With a contact whose `sender_name` was empty, the same flow delivered the literal `{name}`, which is
why the published wording is number-only.
