# الفلو: From Trigger to Sender

## بيعمل إيه

بيستقبل رسالة واتساب واردة، يستخرج منها اللي محتاجه بكود، وبعدين يبعت واحد من خمس أنواع: نص أو صورة أو فيديو
أو صوت أو ملف — كل نوع في نود لوحده، والفلو بيوصل للاتنين اللي محتاجهم.

## التريجر

- النوع: Whats360 Webhook (manual_webhook)، الأكشن `New_Incoming_Message`
- معاه نص الدليل `setup_guide`

## الاتصال والجهاز

اتصال Whats360 واحد على الحساب، والجهاز هو اللي استقبل الرسالة.

## النودز بالترتيب

| # | النود | الأكشن | إصدار مربوط |
|---|---|---|---|
| ١ | `extract` | كود (function) | — |
| ٢ | `Send_Text_Message` | Send Text Message | `rowzeja1mb9e` |
| ٣ | `Send_Image` | Send Image | `row3xzcz3h5v` |
| ٤ | `Send_Video` | Send Video | `rowd9xkweh0m` |
| ٥ | `Send_Audio` | Send Audio | `rowyqb9be99j` |
| ٦ | `Send_Document` | Send Document | `rowv0xtvwiqu` |

## ملاحظات وحدود

- الإصدارات المربوطة كلها أقدم من الحي، فالدليل جوه النودات ممكن يكون القديم لحد Update.
- نود الإرسال بتبعت لمستلم واحد؛ القايمة محتاجة أكشنات الحملات.
- الوصف القديم على الفلو كان: "Sends audio, image, video, document, or text to a given chat JID"
