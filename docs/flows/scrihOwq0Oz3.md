# الفلو: Collect orders and send text replies (نود Order Collector)

## بيعمل إيه

فلو بيستقبل رسالة واتساب، ويدير محادثة جمع طلب خطوة بخطوة، ويسجل الطلب في Dictionary، ويبعت للعميل
رسالة الإكمال، ويحوّل نفس الطلب لرقم و/أو جروب. النود الوحيدة اللي بتكلم Whats360 هي **Order Collector**،
فالفلو مش فيه أي نود إرسال.

- Flow id: `scrihOwq0Oz3` — الحالة Live
- Builder: https://flow.viasocket.com/projects/20642/proj20642/workflow/scrihOwq0Oz3/draft
- Webhook: `https://flow.sokt.io/func/scrihOwq0Oz3` (نفس الرابط اللي في نود التريجر)
- تصدير مُنقّى للتعريف: [scrihOwq0Oz3.json](scrihOwq0Oz3.json)

## التريجر

Webhook (`triggerType: webhook`). الرسالة الواردة بتوصل بجسم فيه `message.chat_jid` والنص وآي دي الرسالة،
و`Order Collector` بتقرأ منهم.

## ترتيب النودز

```
Webhook
  → JS_Code            (يستخرج الشات والنص وآي دي الرسالة)
  → Find_record        (يدوّر على سجل المحادثة في Dictionary)
  → Get_all_records
  → JS_Code_2          (يقرر recordId ويربط الحالة)
  → Order_Collector    (V11 row7zseii4qy — الأكشن الوحيدة اللي بتكلم Whats360)
  → swtcL11hiTOa
       ├── ifcbL11hiTOa → Update_a_record
       └── ifcb3y3lto7T → Create_a_record
  → JS_Code_1
  → Response
```

## نود Order Collector على اللايف

| الحقل | القيمة على اللايف |
| --- | --- |
| Action | `rowytqjdijwn` · event `rowiopil8s6k` · version **V11** `row7zseii4qy` |
| Device | جهاز الحساب المتصل (`whats360user`)، وبيظهر في البانل كاسم الجهاز |
| Start keyword | الكلمة اللي بتبدأ الطلب من الأول |
| Completion / invalid / skip | نصوص الرسايل التلاتة |
| Questions | قايمة الأسئلة (مفتاح → سؤال → نوع) |
| Forward | رقم بكود الدولة و/أو Group ID ينتهي بـ`@g.us` |
| Banned numbers | حقل اختياري `banned_numbers`: أرقام ممنوع تستقبل الطلب، مش بتستخدم كوجهة تحويل |
| Memory | حالة المحادثة بترجع للـDictionary في نفس الفلو |

الرسايل بتطلع من النود نفسها عن طريق `https://whats360.live/api/v1/send-text`، ومفيش نود إرسال منفصلة.

## اللي اتغيّر

- **V11 (2026-12-13):** الوصف بس. كود التنفيذ مطابق لـV10 بايت-بايت (sha256
  `cffcddb0654976e8d145e8cf8ee23e74bcf8916840e4fbb4d341ad361e905fb2`)، والنود اتقرنت على V11 في الدرافت
  واتنشرت.
- النودز القديمة بتوع الإرسال (`Guard_DELETED`, `Send_Text_Message_DELETED`, `Send_Text_Message_1_DELETED`,
  `Send_Text_Message_2_DELETED`) متشالة من الفلو.

## إثبات إنه شغال

أوردر كامل بعد ربط V11: بداية، وبعدها تلات إجابات (نص، رقم، لينك). العميل استلم رسالة الإكمال، ورقم التحويل
استلم الطلب، والجروب استلمه: رسالة `3EB0369FE0CC6B0F692D25` الساعة 2026-12-13T15:32:05Z بنص
`طلب جديد / الاسم؟: هدى / الكمية؟: 5 / اللينك؟: https://example.com/k / --- / الشات: …`.

## اللي مش في التصدير

التصدير فيه ترتيب النودز وأنواعها وإصدارات الأكشنز وبنية الشروط. مش فيه أي قيمة مضبوطة (جهاز، كلمات، أرقام،
Group ID، آي دي Dictionary أو سجل)، ولا آي دي الحساب، ولا إصدار الاتصال — كلها إما placeholder أو مش موجودة.
كود النودز (JS Code وperform code) مش جزء من الفلو.
