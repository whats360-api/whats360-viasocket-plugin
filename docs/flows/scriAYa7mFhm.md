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
| ١ | `Whats360_Order_Alert` | Whats360 Order Alert | `row7j9mpn2y3` |
| ٢ | `Send_Text_Message` | Send Text Message | `rowczekuea24` |
| ٣ | `Send_Image` | Send Image | `rowq1xdzw2zt` |
| ٤ | `Send_Video` | Send Video | `rowsjj8750v0` |
| ٥ | `Send_Audio` | Send Audio | `rowavc35018j` |
| ٦ | `Send_Document` | Send Document | `rowdksz584r7` |
| ٧ | `response` | رد على الطلب | — |

## ملاحظات وحدود

- الإصدارات المربوطة أقدم من الحي، فالدليل اللي بيظهر جوه النود ممكن يكون القديم لحد ما يتدوس Update.
- نودات الميديا بتتبعت ورا بعضها من غير فواصل، والفلو بيتقطع عند ٥٠ ثانية، فطلب فيه أربع ميديا ثقيلة ممكن يتقطع.
- الوصف القديم على الفلو كان: "Sends WhatsApp order alert and optional media to customer"
