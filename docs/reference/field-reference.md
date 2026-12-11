# Field reference — Whats360 — WhatsApp API for viaSocket

Every input field of every action and trigger in the Whats360 app on viaSocket, with the help text that users see next to the field.

- App: Whats360 — WhatsApp API (app rowytqjdijwn, org 20642), 23 actions and 5 triggers.
- 85 rows: 80 input fields plus the 5 trigger setup-guide notes.
- The `help` column is the text stored in each field's `help` property. viaSocket shows it with the field label, and for dropdown, multiselect and boolean fields it also shows `customHelp` when the user types or maps a value.
- Rendered per action by viaSocket: `https://viasocket.com/docs/whats360/<action>.details.md` (for example `https://viasocket.com/docs/whats360/send-text-message.details.md`).
- Checked against the live app on 11 December 2026.

## How the help text reads

- One sentence, plain English, under 160 characters.
- Text inputs start with Enter and end with an example in brackets or after `e.g.`; choice fields start with Select.
- A value the code parses says its format (a JSON array, one option per line, a number of milliseconds).
- Whats360's own defaults are named where the field is left empty and the API applies one.

## Fields

Field names are the field label with its `key` in backticks; flows and code read the key.

| Action / trigger | Field | Required | Type | What it is | Example |
| --- | --- | --- | --- | --- | --- |
| Send Text Message | Device (`instance_id`) | required | dropdown | Select the Whats360 device this action works on. The list comes from your Whats360 account. | ab12cd34ef56 |
| Send Text Message | Recipient (phone number or WhatsApp JID) (`jid`) | required | string | Enter the recipient's phone with country code (201234567890) or full JID (201234567890@s.whatsapp.net). | 201234567890@s.whatsapp.net |
| Send Text Message | Message (`msg`) | required | string | Enter the message text to send, e.g. Your order #1234 is confirmed. | Your order #1234 is confirmed. |
| Send Text Message | Contact name ({name}) / اسم جهة الاتصال (`contact_name`) | optional | string | Optional. Fills {name} in the message, e.g. Ahmed. Leave empty to send {name} as written. | Ahmed |
| Send Text Message | Contact number ({phone}) / رقم جهة الاتصال (`contact_phone`) | optional | string | Optional. Fills {phone} in the message, e.g. 201234567890. Leave empty to send {phone} as written. | 201234567890 |
| Send Text Message | Quote Reference (original message text) (`quote_ref`) | optional | string | Optional. Paste the incoming message text (body.message.content) to quote it above your reply. | Hello, is my order ready? |
| Send Image | Device (`instance_id`) | required | dropdown | Select the Whats360 device this action works on. The list comes from your Whats360 account. | ab12cd34ef56 |
| Send Image | Recipient (phone number or WhatsApp JID) (`jid`) | required | string | Enter the recipient's phone with country code (201234567890) or full JID (201234567890@s.whatsapp.net). | 201234567890@s.whatsapp.net |
| Send Image | Image URL (`imageurl`) | required | string | Enter a public link to the image, e.g. https://example.com/photo.jpg. | https://example.com/photo.jpg |
| Send Image | Caption (`caption`) | optional | string | Enter a caption for the media, e.g. Your order #1234 is confirmed. Leave empty to send none. | Your order #1234 is confirmed. |
| Send Image | Contact name ({name}) / اسم جهة الاتصال (`contact_name`) | optional | string | Optional. Fills {name} in the message, e.g. Ahmed. Leave empty to send {name} as written. | Ahmed |
| Send Image | Contact number ({phone}) / رقم جهة الاتصال (`contact_phone`) | optional | string | Optional. Fills {phone} in the message, e.g. 201234567890. Leave empty to send {phone} as written. | 201234567890 |
| Send Image | Quote Reference (original message text) (`quote_ref`) | optional | string | Optional. Paste the incoming message text (body.message.content) to quote it above your reply. | Hello, is my order ready? |
| Send Video | Device (`instance_id`) | required | dropdown | Select the Whats360 device this action works on. The list comes from your Whats360 account. | ab12cd34ef56 |
| Send Video | Recipient (phone number or WhatsApp JID) (`jid`) | required | string | Enter the recipient's phone with country code (201234567890) or full JID (201234567890@s.whatsapp.net). | 201234567890@s.whatsapp.net |
| Send Video | Video URL (`videourl`) | required | string | Enter a public link to the video, e.g. https://example.com/clip.mp4. | https://example.com/clip.mp4 |
| Send Video | Caption (`caption`) | optional | string | Enter a caption for the media, e.g. Your order #1234 is confirmed. Leave empty to send none. | Your order #1234 is confirmed. |
| Send Video | Contact name ({name}) / اسم جهة الاتصال (`contact_name`) | optional | string | Optional. Fills {name} in the message, e.g. Ahmed. Leave empty to send {name} as written. | Ahmed |
| Send Video | Contact number ({phone}) / رقم جهة الاتصال (`contact_phone`) | optional | string | Optional. Fills {phone} in the message, e.g. 201234567890. Leave empty to send {phone} as written. | 201234567890 |
| Send Video | Quote Reference (original message text) (`quote_ref`) | optional | string | Optional. Paste the incoming message text (body.message.content) to quote it above your reply. | Hello, is my order ready? |
| Send Audio | Device (`instance_id`) | required | dropdown | Select the Whats360 device this action works on. The list comes from your Whats360 account. | ab12cd34ef56 |
| Send Audio | Recipient (phone number or WhatsApp JID) (`jid`) | required | string | Enter the recipient's phone with country code (201234567890) or full JID (201234567890@s.whatsapp.net). | 201234567890@s.whatsapp.net |
| Send Audio | Audio URL (`audiourl`) | required | string | Enter a public link to the audio file, e.g. https://example.com/note.mp3. | https://example.com/note.mp3 |
| Send Document | Device (`instance_id`) | required | dropdown | Select the Whats360 device this action works on. The list comes from your Whats360 account. | ab12cd34ef56 |
| Send Document | Recipient (phone number or WhatsApp JID) (`jid`) | required | string | Enter the recipient's phone with country code (201234567890) or full JID (201234567890@s.whatsapp.net). | 201234567890@s.whatsapp.net |
| Send Document | Document URL (`docurl`) | required | string | Enter a public link to the document, e.g. https://example.com/invoice.pdf. | https://example.com/invoice.pdf |
| Send Document | Caption (`caption`) | optional | string | Enter a caption for the media, e.g. Your order #1234 is confirmed. Leave empty to send none. | Your order #1234 is confirmed. |
| Send Document | Contact name ({name}) / اسم جهة الاتصال (`contact_name`) | optional | string | Optional. Fills {name} in the message, e.g. Ahmed. Leave empty to send {name} as written. | Ahmed |
| Send Document | Contact number ({phone}) / رقم جهة الاتصال (`contact_phone`) | optional | string | Optional. Fills {phone} in the message, e.g. 201234567890. Leave empty to send {phone} as written. | 201234567890 |
| Send Document | Quote Reference (original message text) (`quote_ref`) | optional | string | Optional. Paste the incoming message text (body.message.content) to quote it above your reply. | Hello, is my order ready? |
| List Devices | Response Fields (`response_fields`) | optional | multiselect | Select the fields to return. Leave empty to return every field. | ["id","name"] |
| Get Device Status | Device (`instance_id`) | required | dropdown | Select the Whats360 device this action works on. The list comes from your Whats360 account. | ab12cd34ef56 |
| Get Device QR Code | Device (`instance_id`) | required | dropdown | Select the Whats360 device this action works on. The list comes from your Whats360 account. | ab12cd34ef56 |
| List Campaigns | Device (`instance_id`) | required | dropdown | Select the Whats360 device this action works on. The list comes from your Whats360 account. | ab12cd34ef56 |
| List Campaigns | Response Fields (`response_fields`) | optional | multiselect | Select the fields to return. Leave empty to return every field. | ["id","name"] |
| Get Campaign Status | Device (`instance_id`) | required | dropdown | Select the Whats360 device this action works on. The list comes from your Whats360 account. | ab12cd34ef56 |
| Get Campaign Status | Campaign (`campaign_id`) | required | dropdown | Select the campaign this action works on. | 12 |
| Create Campaign | Device (`instance_id`) | required | dropdown | Select the Whats360 device this action works on. The list comes from your Whats360 account. | ab12cd34ef56 |
| Create Campaign | Campaign Name (`name`) | required | string | Enter a name for the campaign, e.g. August offers. | August offers |
| Create Campaign | Message (`message_content`) | required | string | Enter the campaign message text. {{name}} inserts the recipient's name, e.g. Hello {{name}}. | Hello {{name}}, our offers are live. |
| Create Campaign | Campaign Type (`campaign_type`) | optional | dropdown | Select Promotional or Transactional. Leave empty to use the account default. | promotional |
| Create Campaign | Daily Limit (`daily_limit`) | optional | number | Enter the maximum messages per day, e.g. 500. Default 500, maximum 1000. | 500 |
| Create Campaign | Minimum Delay (ms) (`min_delay_ms`) | optional | number | Enter the shortest wait between two messages in milliseconds, e.g. 3000. Default 3000. | 3000 |
| Create Campaign | Maximum Delay (ms) (`max_delay_ms`) | optional | number | Enter the longest wait between two messages in milliseconds, e.g. 7000. Default 7000. | 7000 |
| Create Campaign | Batch Size (`batch_size`) | optional | number | Enter how many messages go in one batch, 1 to 50, e.g. 20. Default 20. | 20 |
| Create Campaign | Batch Pause (`batch_pause_min`) | optional | number | Enter the pause between batches, e.g. 5. Whats360 does not confirm the unit in its docs. | 5 |
| Create Campaign | Send From Hour (`send_hour_start`) | optional | dropdown | Select the hour sending starts, e.g. 08:00. Default 08:00. | 8 |
| Create Campaign | Send Until Hour (`send_hour_end`) | optional | dropdown | Select the hour sending stops, e.g. 22:00. Default 22:00. | 22 |
| Create Campaign | Variables (`variables`) | optional | dictionary | Optional. Key and value pairs used as {{key}} in the message, e.g. store = Whats360. | store = Whats360 |
| Add Campaign Recipients | Device (`instance_id`) | required | dropdown | Select the Whats360 device this action works on. The list comes from your Whats360 account. | ab12cd34ef56 |
| Add Campaign Recipients | Campaign (`campaign_id`) | required | dropdown | Select the campaign this action works on. | 12 |
| Add Campaign Recipients | Recipients (`recipients`) | required | string | Enter a JSON array, e.g. [{"phone":"201234567890","name":"Ahmed"}], or phone numbers separated by commas. | [{"phone":"201234567890","name":"Ahmed"}] |
| Start Campaign | Device (`instance_id`) | required | dropdown | Select the Whats360 device this action works on. The list comes from your Whats360 account. | ab12cd34ef56 |
| Start Campaign | Campaign (`campaign_id`) | required | dropdown | Select the campaign this action works on. | 12 |
| Pause Campaign | Device (`instance_id`) | required | dropdown | Select the Whats360 device this action works on. The list comes from your Whats360 account. | ab12cd34ef56 |
| Pause Campaign | Campaign (`campaign_id`) | required | dropdown | Select the campaign this action works on. | 12 |
| Resume Campaign | Device (`instance_id`) | required | dropdown | Select the Whats360 device this action works on. The list comes from your Whats360 account. | ab12cd34ef56 |
| Resume Campaign | Campaign (`campaign_id`) | required | dropdown | Select the campaign this action works on. | 12 |
| Stop Campaign | Device (`instance_id`) | required | dropdown | Select the Whats360 device this action works on. The list comes from your Whats360 account. | ab12cd34ef56 |
| Stop Campaign | Campaign (`campaign_id`) | required | dropdown | Select the campaign this action works on. | 12 |
| Delete Campaign | Device (`instance_id`) | required | dropdown | Select the Whats360 device this action works on. The list comes from your Whats360 account. | ab12cd34ef56 |
| Delete Campaign | Campaign (`campaign_id`) | required | dropdown | Select the campaign this action works on. | 12 |
| New Incoming Message | Setup guide note | optional | help | Webhook setup instructions shown in the step. Not an input; nothing to fill. | - |
| Create Device | Device ID (`device_id`) | required | string | Enter a short ID using letters, digits and dashes, e.g. store-2. Flows use it to refer to the device. | store-2 |
| Create Device | Device Name (`device_name`) | optional | string | Enter a name to recognise the device, e.g. Cairo store. Leave empty to use the device ID. | Cairo store |
| Connect Device | Device (`instance_id`) | required | dropdown | Select the Whats360 device this action works on. The list comes from your Whats360 account. | ab12cd34ef56 |
| Disconnect Device | Device (`instance_id`) | required | dropdown | Select the Whats360 device this action works on. The list comes from your Whats360 account. | ab12cd34ef56 |
| Delete Device | Device (`instance_id`) | required | dropdown | Select the Whats360 device this action works on. The list comes from your Whats360 account. | ab12cd34ef56 |
| Outgoing Message Sent | Setup guide note | optional | help | Webhook setup instructions shown in the step. Not an input; nothing to fill. | - |
| Message Send Failed | Setup guide note | optional | help | Webhook setup instructions shown in the step. Not an input; nothing to fill. | - |
| Subscription Ending | Setup guide note | optional | help | Webhook setup instructions shown in the step. Not an input; nothing to fill. | - |
| Send Numbered Options | Device (`instance_id`) | required | dropdown | Select the Whats360 device this action works on. The list comes from your Whats360 account. | ab12cd34ef56 |
| Send Numbered Options | Recipient (phone number or WhatsApp JID) (`jid`) | required | string | Enter the recipient's phone with country code (201234567890) or full JID (201234567890@s.whatsapp.net). | 201234567890@s.whatsapp.net |
| Send Numbered Options | Question (`question`) | required | string | Enter the question shown above the numbered list, e.g. Choose the service you need. | Choose the service you need |
| Send Numbered Options | Options (one per line) (`options`) | required | string | Enter one choice per line, e.g. Shipping on line 1 and Shipment on line 2. Lines are numbered automatically. | Shipping on line 1, Shipment on line 2 |
| Send Numbered Options | Minimum delay (seconds) (`min_delay_seconds`) | optional | number | Optional. Shortest random wait before sending, 0 to 10 seconds, e.g. 0. | 0 |
| Send Numbered Options | Maximum delay (seconds) (`max_delay_seconds`) | optional | number | Optional. Longest random wait before sending, up to 10 seconds, e.g. 5. | 5 |
| Numbered Option Reply | Setup guide note | optional | help | Webhook setup instructions shown in the step. Not an input; nothing to fill. | - |
| Numbered Option Reply | Keyword map (one option per line) (`keyword_map`) | required | string | Enter one line per option as label \| keywords, e.g. 1) Shipping \| shipping, ship. Put longer keywords first. | 1) Shipping \| shipping, ship (line 1), 2) Shipment \| shipment, order (line 2) |
| Numbered Option Reply | Matching mode / طريقة المطابقة (`match_mode`) | required | dropdown | Select how a reply matches: contains the keyword, a whole word, or the whole message. | contains |
| Numbered Option Reply | Catch-all label / الرد على أي رسالة أخرى (`catch_all`) | optional | string | Optional. Label used when no keyword matches, e.g. Other. | Other |
| Match Numbered Reply | Incoming message text / نص الرسالة الواردة (`message_text`) | required | string | Enter the incoming message text to match, e.g. body.message.content from New Incoming Message. | 1 |
| Match Numbered Reply | Keyword map (one option per line) (`keyword_map`) | required | string | Enter one line per option as label \| keywords, e.g. 1) Shipping \| shipping, ship. Put longer keywords first. | 1) Shipping \| shipping, ship (line 1), 2) Shipment \| shipment, order (line 2) |
| Match Numbered Reply | Matching mode / طريقة المطابقة (`match_mode`) | required | dropdown | Select how a reply matches: contains the keyword, a whole word, or the whole message. | contains |
| Match Numbered Reply | Catch-all label / الرد على أي رسالة أخرى (`catch_all`) | optional | string | Optional. Label used when no keyword matches, e.g. Other. | Other |
