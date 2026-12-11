# Send Text Message

<!-- hand-added warning, keep it if this page is regenerated -->
> ⚠️ إرسال فردي: رقم واحد ورسالة واحدة. ممنوع تستخدمها لقايمة مستلمين، لأنها بتبعت ورا بعضها من غير فواصل. للإرسال الجماعي استخدم نود الحملات.
>
> ⚠️ Single send only: one recipient, one message. Do not use with a recipient list, sends fire back to back with no spacing. Use the campaign action for bulk sends.


- key: `send_text_message`
- type: action (CREATE / Send)
- version: V1

## What it does

Sends one WhatsApp text message from a Whats360 device to one chat and returns Whats360's envelope: message, success, and response with id, chat_jid, timestamp, type and sent_by_staff. Example: a WooCommerce order is paid, then send "Order #1234 is confirmed" to 201030741766@s.whatsapp.net. Recipient takes a phone number (201030741766) or a full JID (201030741766@s.whatsapp.net, a linked ID ending in @lid, or a group ending in @g.us); a plain number is converted to <number>@s.whatsapp.net. Message is the text body itself, not a template name or an ID. Device is the Whats360 device that sends, not the recipient. Fails with Whats360's own error when the device is not connected or WhatsApp rejects the send (HTTP 463).

يرسل رسالة واتساب نصية واحدة من جهاز Whats360 إلى محادثة واحدة ويعيد معرّف الرسالة وحالة الإرسال. المستقبل يقبل رقم هاتف أو معرّف JID كامل، والنص هو جسم الرسالة نفسه.

## Limits and traps / الحدود والمصايد

<!-- hand-added section, keep it if this page is regenerated -->

**One recipient, one message.** The recipient field takes one phone number or one chat_jid, and each run sends one message. Sends fire immediately, back to back, with no spacing between them.
*How we know:* a live flow with five send nodes delivered five messages in under three seconds, two of them in the same second, from the timestamps Whats360 returned for each node.

**مستقبل واحد ورسالة واحدة.** خانة المستقبل بتاخد رقم واحد أو chat_jid واحد، وكل تشغيل بيبعت رسالة واحدة. الإرسال بيبدأ فورًا وورا بعضه من غير أي فواصل.
*إزاي عرفنا:* فلو حقيقي فيه خمس عقد إرسال وصّل خمس رسايل في أقل من تلات ثواني، واتنين منهم في نفس الثانية، من التوقيتات اللي Whats360 رجّعها في كل عقدة.

**The normal way to fill the recipient is the map icon, not typing.** The trigger hands you `chat_jid`, and that is the value a send needs: Actions → New Incoming Message → message → chat_jid. A typed value works too, but a mapped one cannot drift from the event that caused the send.
*How we know:* `chat_jid` is on the trigger's output list and the send field accepts a number or a full JID; a mapped path is what the published sheet flow uses.

**الطريق الطبيعي لخانة المستقبل هو أيقونة الربط، مش الكتابة بإيدك.** التريجر بيطلع `chat_jid`، وده اللي الإرسال محتاجه: Actions → New Incoming Message → message → chat_jid. القيمة المكتوبة بإيدك بتنفع برضه، بس المربوطة ما ينفعش تختلف عن الحدث اللي عمل الإرسال.
*إزاي عرفنا:* `chat_jid` موجود في حقول التريجر، وخانة الإرسال بتقبل رقم أو JID كامل، والفلو المنشور بيستخدم مسار مربوط.

**Self-send goes to the account's own chat.** If the recipient is the sending device's own number, the send is accepted and returns a message id, but the message lands in that account's self chat, not as a normal incoming message to a customer.
*How we know:* in a live run where the row's phone was the sending device's number, the response carried that same number as `chat_jid` with `is_from_me: true`.

**الإرسال لنفسك بيروح لشات الحساب مع نفسه.** لو المستقبل هو نفس رقم الجهاز اللي بيبعت، الإرسال بينجح وبيرجّع معرّف رسالة، بس الرسالة بتروح لشات الحساب مع نفسه، مش لعيل عميل.
*إزاي عرفنا:* في تشغيل حقيقي رقم الصف كان نفس رقم الجهاز اللي بيبعت، والرد رجّع نفس الرقم في `chat_jid` مع `is_from_me: true`.

**Bulk belongs to the campaign actions, not here.** Add Campaign Recipients already takes a whole list in one call: a JSON array of objects with phone and name, or numbers separated by comma, space or semicolon. Campaign sends are paced on Whats360's side, so a campaign is the only route that respects spacing.
*How we know:* Add Campaign Recipients called with three recipients returned `added: 3`; a three-recipient campaign with min and max interval both at 15000 ms moved its counters 0 → 2 → 3 over about two minutes, while plain send nodes delivered five messages in three seconds on the same account.

**الإرسال الجماعي ليه أكشنات الحملات، مش هنا.** Add Campaign Recipients بياخد القايمة كلها في نداء واحد: JSON array من objects فيها phone وname، أو أرقام مفصولة بفاصلة أو مسافة أو فاصلة منقوطة. وإرسال الحملة متباعد من ناحية Whats360، فالحملة هي الطريق الوحيد اللي بيحترم المسافات.
*إزاي عرفنا:* Add Campaign Recipients لما اتنادى بتلات مستقبلين رجّع `added: 3`؛ وحملة بتلات مستقبلين وmin وmax الاتنين 15000 مللي ثانية حرّكت العدادات من 0 لـ2 لـ3 في حوالي دقيقتين، في نفس الوقت اللي عقد الإرسال العادية وصّلت خمس رسايل في تلات ثواني.

**A flow is aborted at 50 seconds.** Anything that has to send many messages has to finish inside that window, and it cannot: one send per message with no spacing fills the window in seconds. Batching inside a flow does not work; use a campaign.
*How we know:* 50 seconds is the platform's limit. One flow record from our tests carried `timeout: 58000` ms, so plan for 50 seconds and treat the record value as the outer bound.

**الفلو بيتقطع عند 50 ثانية.** أي حاجة عايزة تبعت رسايل كتير لازم تخلص في المدة دي، وده مش بيحصل: إرسال لكل رسالة من غير فواصل بيقفل النافذة في ثواني. التجميع جوه الفلو مش بيشتغل؛ استخدم حملة.
*إزاي عرفنا:* الـ50 ثانية حد المنصة. وسجل فلو من تجاربنا كان فيه `timeout: 58000` مللي ثانية، فاحسب على 50 ثانية واعتبر قيمة السجل هي الحد الأقصى.

**No loop node exists, so a sheet row needs one send node per row.** Each node maps its own row: Actions → List Rows in Sheet → data → data[n] → column, where n is the row index starting at 0.
*How we know:* the editor offers no loop node, and the published sheet flow has one send node per row with `data[0]` on the first and `data[1]` on the second.

**مفيش نود لوب، فكل صف في الشيت محتاج عقدة إرسال لوحده.** كل عقدة بتربط صفها: Actions → List Rows in Sheet → data → data[n] → العمود، وn هو ترتيب الصف من 0.
*إزاي عرفنا:* المحرر ما فيهوش نود لوب، والفلو المنشور فيه عقدة إرسال لكل صف، `data[0]` في الأولى و`data[1]` في التانية.

**The Message field substitutes only {name} and {phone}.** Those two come from the contact name and contact number fields. Any other value, a row from a sheet or a name from another app, has to arrive inside the text itself.
*How we know:* the two placeholders are documented on the contact fields and filled from them; anything else is sent as literal text.

**خانة الرسالة بتستبدل `{name}` و`{phone}` بس.** الاتنين جايين من خانات اسم جهة الاتصال ورقمها. وأي قيمة تانية، صف من شيت أو اسم من تطبيق تاني، لازم توصل جوه النص نفسه.
*إزاي عرفنا:* البلاسهولدرز الاتنين متوثقين على خانات جهة الاتصال وبيتملوا منهم؛ وأي حاجة تانية بتتبعت كنص زي ما هي.

## Input fields

| field | label | type | required | help |
|---|---|---|---|---|
| `instance_id` | Device | dropdown | yes | Select the WhatsApp device that sends the message. |
| `jid` | Chat ID | string | yes | Enter the recipient's WhatsApp ID: country code and number, then @s.whatsapp.net (201234567890@s.whatsapp.net), or a group ID ending in @g.us. |
| `msg` | Message | string | yes | Enter the message text to send (Your order #1234 is confirmed). |

## Output fields

| path | type |
|---|---|
| `message` | str |
| `success` | bool |
