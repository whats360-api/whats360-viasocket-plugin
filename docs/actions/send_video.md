# Send Video

<!-- hand-added warning, keep it if this page is regenerated -->
> ⚠️ إرسال فردي: رقم واحد ورسالة واحدة. ممنوع تستخدمها لقايمة مستلمين، لأنها بتبعت ورا بعضها من غير فواصل. للإرسال الجماعي استخدم نود الحملات.
>
> ⚠️ Single send only: one recipient, one message. Do not use with a recipient list, sends fire back to back with no spacing. Use the campaign action for bulk sends.


- key: `send_video`
- type: action (CREATE / Send)
- version: V1

## What it does

Sends one video from a public URL to one chat and returns Whats360's envelope with the message id, media_url, media_mime and timestamp. Example: send https://example.com/demo.mp4 with the caption "Product demo" to 201030741766@s.whatsapp.net. Video URL must be publicly reachable by Whats360; the link is fetched server side, so a private or expiring link fails. Caption is the text shown with the video, leave it empty for a bare video. Recipient takes a phone number or a full JID, and a plain number is converted to <number>@s.whatsapp.net.

يرسل فيديو واحد من رابط عام إلى محادثة واحدة ويعيد معرّف الرسالة ونوع الملف.

## Input fields

| field | label | type | required | help |
|---|---|---|---|---|
| `instance_id` | Device | dropdown | yes | Select the WhatsApp device that sends the message. |
| `jid` | Chat ID | string | yes | Enter the recipient's WhatsApp ID: country code and number, then @s.whatsapp.net (201234567890@s.whatsapp.net), or a group ID ending in @g.us. |
| `videourl` | Video URL | string | yes | Enter a public link to the video (https://example.com/clip.mp4). WhatsApp must be able to open it. |
| `caption` | Caption | string | no | Enter a caption to send with the media. Leave empty to send without one. |

## Output fields

| path | type |
|---|---|
| `message` | str |
| `success` | bool |
