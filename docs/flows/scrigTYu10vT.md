# الفلو: تغطية كل نودات البلاج (بدون عنوان)

## بيعمل إيه

فلو تغطية: تريجر Subscription Ending ومعه ٢٥ نود، واحدة لكل أكشن منشور في البلاج، كلهم فاضيين من غير اتصال ولا قيم.
الغرض إن كل نود تتفتح وتتراجع في مكان واحد، مش إن الفلو يشتغل.

## التريجر

- الأكشن `Subscription_Ending` (manual_webhook)، وحالته مسودة (isDrafted: true)
- معاه `setup_guide` و`node_guide`

## الاتصال والجهاز

مفيش اتصال متثبت على أي نود، ومفيش جهاز مكتوب.

## النودز (٢٥، بترتيب الفلو)

`Whats360_Order_Alert` · `Send_Document` · `Send_Numbered_Options` · `Chatbot` · `Group_Sender` ·
`Whats360_Order_Alert_1` · `Send_Image` · `Send_Video` · `Send_Audio` · `List_Devices` · `Get_Device_Status` ·
`Get_Device_QR_Code` · `Create_Device` · `Connect_Device` · `Disconnect_Device` · `Delete_Device` ·
`List_Campaigns` · `Get_Campaign_Status` · `Create_Campaign` · `Add_Campaign_Recipients` · `Start_Campaign` ·
`Pause_Campaign` · `Resume_Campaign` · `Stop_Campaign` · `Delete_Campaign`

كل نود مربوطة بإصدارها الحي وقت التصدير (مثال: Chatbot `rowgwqhgyihw` V19، Group Sender `rowobox2wocl` V24).

## ملاحظات وحدود

- فلو مرجعي: تشغيله زي ما هو مش هيبعت ولا هيجيب حاجة لأن الحقول فاضية.
- مش تريجر إنتاجي: Subscription Ending بيفير على نهاية الاشتراك، مش على رسالة واردة.
