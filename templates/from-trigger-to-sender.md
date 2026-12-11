# Blueprint: From Trigger to Sender (Whats360 on ViaSocket)

Blueprint for ViaSocket · Arabic version: [from-trigger-to-sender-ar.md](from-trigger-to-sender-ar.md) · How templates and blueprints work here: [README.md](README.md)

> ⚠️ إرسال فردي: رقم واحد ورسالة واحدة. ممنوع تستخدمها لقايمة مستلمين، لأنها بتبعت ورا بعضها من غير فواصل. للإرسال الجماعي استخدم نود الحملات.
>
> ⚠️ Single send only: one recipient, one message. Do not use with a recipient list, sends fire back to back with no spacing. Use the campaign action for bulk sends.

A reference workflow: a WhatsApp message arrives, and the flow answers the same chat with
text plus image, video, audio and document.

This blueprint contains no API keys, no connection IDs, no device IDs and no real phone
numbers. Everywhere a connection or a number is needed, pick your own.

---

## What you build

Order of nodes:

1. Trigger - Whats360 Webhook (Whats360)
2. Send Text Message (Whats360)
3. Send Image (Whats360)
4. Send Video (Whats360)
5. Send Audio (Whats360)
6. Send Document (Whats360)

All five send nodes hang off Whats360 Webhook in a single chain. No JS step, no parsing step.

---

## Node 1 - Whats360 Webhook

* Action: Whats360 > Whats360 Webhook
* Connection: **none.** The node holds no connection, no device and no account field, and asks for no
  key. Do not go looking for a dropdown on it; there is not one.
* The node makes its own webhook URL. The account is chosen on the Whats360 side, by the webhook row
  that posts to that URL, so this one manual step is required, in this order:
  1. Copy the **Webhook URL** the step shows.
  2. In Whats360 open **Webhooks** (`whats360.live/user/webhooks`); the form **إنشاء ويب هوك جديد** is
     at the top of the page.
  3. Fill **اسم الويب هوك** (webhook name) with anything you will recognise.
  4. Leave the direction on **إرسال بيانات (عند الإرسال)**.
  5. Paste the URL into **URL**.
  6. Under **أنواع الأحداث** tick **رسالة واردة** only.
  7. Leave **Secret (اختياري - للتحقق من مصدر الطلبات)** empty.
  8. Save the row, then turn it on with the row's activate switch. The row shows as active.
  9. Send a WhatsApp message to the device: a run appears in the flow's run log.

  The device that receives is whatever device sits on the account that owns that webhook row. Nothing
  on this node picks it.

Fields you will use downstream:

| Field | Use |
|---|---|
| `body.message.chat_jid` | the reply target |
| `body.message.sender_name` | the sender's own WhatsApp name (can be empty) |
| `body.message.content` | the incoming text |
| `body.message.type` | text / image / audio ... |
| `body.message.id` | provider message id, for logs |
| `body.message.sender_jid` | LID, **not** a reply address |
| `body.message.media_url`, `media_mime` | media on the incoming message |
| `body.phone`, `body.instance_id` | the receiving device, not the sender |

---

**Group messages.** The same trigger delivers them: `body.message.is_group` is `true` and
`body.message.chat_jid` is the group id ending in `@g.us`, so the five replies land in the group. The
sender arrives as a `@lid` id with a display name and no phone number. Mentions are not supported, and a
send into a group has not been verified against the API.

---

## Nodes 2 to 6 - the five send actions

Common to all five:

* Connection: **pick your own Whats360 connection**
* Device: **pick your own device** (the sender)
* Recipient: mapped from `body.message.chat_jid` through the field's mapping icon
* Never type the variable into the field. A typed `{{body.message.chat_jid}}` is sent
  literally and the API answers `invalid JID: unexpected number of dots in JID`.

| Node | Action | Field | Value |
|---|---|---|---|
| 2 | Send Text Message | Recipient | mapped: `body.message.chat_jid` |
| 2 | Send Text Message | Message | `أهلاً بك، تم استلام رسالتك من الرقم {phone}` |
| 2 | Send Text Message | Contact name (optional) | mapped: `body.message.sender_name` |
| 2 | Send Text Message | Contact number (optional) | mapped: `body.message.chat_jid` |
| 2 | Send Text Message | Quote Reference | leave empty unless you want a quoted reply |
| 3 | Send Image | Recipient | mapped: `body.message.chat_jid` |
| 3 | Send Image | Image URL | a public image URL that any fetcher can download |
| 4 | Send Video | Recipient | mapped: `body.message.chat_jid` |
| 4 | Send Video | Video URL | a public video URL |
| 5 | Send Audio | Recipient | mapped: `body.message.chat_jid` |
| 5 | Send Audio | Audio URL | a public audio URL |
| 6 | Send Document | Recipient | mapped: `body.message.chat_jid` |
| 6 | Send Document | Document URL | a public document URL |

Media URLs verified to work (the API downloads the file itself, so the host must allow a
non-browser fetcher):

* Image: `https://raw.githubusercontent.com/github/explore/main/topics/python/python.png`
* Video: `https://test-videos.co.uk/vids/bigbuckbunny/mp4/h264/360/Big_Buck_Bunny_360_10s_1MB.mp4`
* Audio: `https://download.samplelib.com/mp3/sample-3s.mp3`
* Document: `https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf`

Hosts that fail with `download failed with status 403`: `upload.wikimedia.org`,
`www.w3schools.com`.

---

## How to map a field (the part people get wrong)

1. Click the small icon at the bottom-right inside the field.
2. Hover Whats360 Webhook step name.
3. Hover `message`.
4. Click the field you want.

After saving, the panel can still show `Unsaved Changes` and `This field can't be empty`.
Close and re-open the node: if it shows `Modified`, the save worked.

---

## Publish

Saving a node is not enough. Click **Publish** in the toolbar and confirm in the dialog.
Until you do, live traffic runs the previous version.

---

## Worked example (from the private test run)

Real inbound text message; the flow answered in the same chat:

* Text reply, message id `3EB00A82F4B182828DDD5A`,
  delivered text: `أهلاً أحمد، تم استلام رسالتك من الرقم <recipient>@s.whatsapp.net`
* Image, id `3EB087F31089DA80576B58`, `image/png`, 8991 bytes
* Video, id `3EB06EDA7AFF5E0EA6C3C6`, `video/mp4`, 991017 bytes
* Audio, id `3EB019DD327E691B2F9D86`, `audio/ogg; codecs=opus`, 29372 bytes, 7 s
* Document, id `3EB0DCDD3C5C996A4B4004`, `application/pdf`, 13264 bytes

Two lessons from that run:

* `sender_name` can arrive as an empty string. When it is empty the placeholder is **not**
  substituted and `{name}` reaches the customer literally. Keep customer-facing text
  number-only unless you know a name is present.
* `{phone}` renders in JID form (`<number>@s.whatsapp.net`) because `chat_jid` is the only
  sender number the payload carries.

---

## Getting this flow to another user

ViaSocket does not document a JSON export or import. Two supported routes:

1. **Template**: in the flow list, open the workflow's ⋮ menu, choose Share, then Create
   Template. It is published on the ViaSocket Templates page with a URL you can share, and
   you can unpublish it later. A template carries the steps, app selections and app events,
   but **not** connected accounts, workflow data, or the values typed into fields. The user
   who opens it must pick their own connection, device and values.
2. **Duplicate**: the same ⋮ menu has Duplicate, which copies the flow into the same or
   another workspace. Connections already present in the destination workspace carry over.

Because field values and connections are never carried over, this blueprint is still the
fastest path for a new user even when a template is published.

Sources: https://viasocket.com/help/workflow/managing-workflows-1/create-and-share-a-template
and the ViaSocket help page on duplicating workflows across workspaces.
