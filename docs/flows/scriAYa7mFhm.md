# الفلو: WhatsApp order alert with media replies

## بيعمل إيه

بيستقبل طلب من متجر على ويب هوك، يترجمه نود Order Alert لحقول جاهزة، ويبعت للعميل رسالة نصية ومعاها الملف أو الصورة
أو الفيديو أو الصوت اللي في الطلب، وبيرد على اللي نادى الويب هوك برد.

## التريجر

- النوع: webhook عام (triggerType: webhook) — مش تريجر البلاج، الويب هوك بيستقبل جسم الطلب من المتجر
- النود `response` في الآخر بترد على نفس الطلب

## الاتصال والجهاز

كل نودات الإرسال شغالة على اتصال Whats360 واحد، والجهاز بيتحدد على كل نود إرسال لوحده.

## النودز بالترتيب

| # | النود | الأكشن | إصدار مربوط |
|---|---|---|---|
| ١ | `Whats360_Order_Alert` | Whats360 Order Alert | `<ROW_ID>` |
| ٢ | `Send_Text_Message` | Send Text Message | `<ROW_ID>` |
| ٣ | `Send_Image` | Send Image | `<ROW_ID>` |
| ٤ | `Send_Video` | Send Video | `<ROW_ID>` |
| ٥ | `Send_Audio` | Send Audio | `<ROW_ID>` |
| ٦ | `Send_Document` | Send Document | `<ROW_ID>` |
| ٧ | `response` | رد على الطلب | — |

## ملاحظات وحدود

- الإصدارات المربوطة أقدم من الحي، فالدليل اللي بيظهر جوه النود ممكن يكون القديم لحد ما يتدوس Update.
- نودات الميديا بتتبعت ورا بعضها من غير فواصل، والفلو بيتقطع عند ٥٠ ثانية، فطلب فيه أربع ميديا ثقيلة ممكن يتقطع.
- الوصف القديم على الفلو كان: "Sends WhatsApp order alert and optional media to customer"
