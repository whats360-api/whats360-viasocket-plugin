# Send Image

<!-- hand-added warning, keep it if this page is regenerated -->
> ⚠️ إرسال فردي: رقم واحد ورسالة واحدة. ممنوع تستخدمها لقايمة مستلمين، لأنها بتبعت ورا بعضها من غير فواصل. للإرسال الجماعي استخدم نود الحملات.
>
> ⚠️ Single send only: one recipient, one message. Do not use with a recipient list, sends fire back to back with no spacing. Use the campaign action for bulk sends.


- key: `send_image`
- type: action (CREATE / Send)
- version: V1

## What it does

Sends one image from a public URL to one chat and returns Whats360's envelope with the message id, media_url, media_mime and timestamp. Example: send https://example.com/invoice.png with the caption "Your invoice" to 201030741766@s.whatsapp.net. Image URL must be a public link Whats360 can fetch, not a local file and not a base64 string; the file is downloaded by Whats360, so a link behind a login fails. Caption is the text shown under the image, leave it empty for a bare image. Recipient rules are the same as Send Text Message: phone number or full JID, and a plain number is converted to <number>@s.whatsapp.net.

يرسل صورة واحدة من رابط عام إلى محادثة واحدة ويعيد معرّف الرسالة ونوع الملف ورابط الوسيط.

## Input fields

| field | label | type | required | help |
|---|---|---|---|---|
| `instance_id` | Device | dropdown | yes | Select the WhatsApp device that sends the message. |
| `jid` | Chat ID | string | yes | Enter the recipient's WhatsApp ID: country code and number, then @s.whatsapp.net (201234567890@s.whatsapp.net), or a group ID ending in @g.us. |
| `imageurl` | Image URL | string | yes | Enter a public link to the image (https://example.com/photo.jpg). WhatsApp must be able to open it. |
| `caption` | Caption | string | no | Enter a caption to send with the media. Leave empty to send without one. |

## Output fields

| path | type |
|---|---|
| `message` | str |
| `success` | bool |
