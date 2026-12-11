# Send Audio

<!-- hand-added warning, keep it if this page is regenerated -->
> ⚠️ إرسال فردي: رقم واحد ورسالة واحدة. ممنوع تستخدمها لقايمة مستلمين، لأنها بتبعت ورا بعضها من غير فواصل. للإرسال الجماعي استخدم نود الحملات.
>
> ⚠️ Single send only: one recipient, one message. Do not use with a recipient list, sends fire back to back with no spacing. Use the campaign action for bulk sends.


- key: `send_audio`
- type: action (CREATE / Send)
- version: V1

## What it does

Sends one audio file from a public URL to one chat as a voice note and returns Whats360's envelope with the message id, media_url, media_mime and timestamp. Example: send https://example.com/greeting.mp3 to 201030741766@s.whatsapp.net. Audio URL must be public and directly downloadable; Whats360 converts it, and the response reports the converted type, for example audio/ogg with the opus codec. There is no caption field for audio: use Send Text Message for text that should accompany the file. Recipient takes a phone number or a full JID.

يرسل ملف صوتي واحد من رابط عام كرسالة صوتية ويعيد معرّف الرسالة ونوع الملف بعد التحويل.

## Input fields

| field | label | type | required | help |
|---|---|---|---|---|
| `instance_id` | Device | dropdown | yes | Select the WhatsApp device that sends the message. |
| `jid` | Chat ID | string | yes | Enter the recipient's WhatsApp ID: country code and number, then @s.whatsapp.net (201234567890@s.whatsapp.net), or a group ID ending in @g.us. |
| `audiourl` | Audio URL | string | yes | Enter a public link to the audio file (https://example.com/note.mp3). WhatsApp must be able to open it. |

## Output fields

| path | type |
|---|---|
| `message` | str |
| `success` | bool |
