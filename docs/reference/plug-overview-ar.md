# البلاجن في لمحة

<!-- صفحة مكتوبة بالإيد لوثائق الفريز بتاريخ 2026-12-11. -->

التطبيق ده على باي سوكيت إيه، والاتصال بيه بيشتغل إزاي، ورابط الويب هوك بييجي منين، وتجيب المساعدة
منين. باقي صفحات المستودع بتفصّل أكتر؛ الصفحة دي هي الباب.

English: [plug-overview.md](plug-overview.md).

## هو إيه

**Whats360 — WhatsApp API** على باي سوكيت: تبعت رسايل واتساب من جهاز Whats360 بتاعك جوه فلو،
وتتفاعل مع الرسايل اللي بتوصل عليه.

- المتجر: https://viasocket.com/integrations/whats360
- معرّف التطبيق `rowytqjdijwn` · slug `whats360` · org 20642 · الجمهور Public
- 24 أكشن و5 تريجرات، في Communication / Marketing / Notifications / Commerce
- الموقع: https://whats360.live
- الدعم: https://whats360.live/user/tickets · واتساب الدعم +201030741766

مفيش حاجة مستضافة عندنا: الرسالة بتخرج من حساب Whats360 وجهازك انت، وأحداث الويب هوك بتيجي من
Whats360 للفلو. البلاجن هو الكوبري.

## الاتصال بيشتغل إزاي

**الاتصال الواحد في باي سوكيت بيتبط بحساب وتس 360 واحد.** الحساب ده ممكن يكون فيه أكتر من جهاز،
وبيتحدد الجهاز المرسل في كل أكشن على حدة، والفلو بيشتغل على حساب واحد. لو عندك أكتر من حساب، كل
حساب له اتصال مستقل.

- الاتصال من نوع Basic: توكن ومعرّف جهاز من Whats360. بتعمله مرة لكل حساب، على أول نود بتضيفها،
  وبتستخدمه في كل نود بعد كده.
- خانة Device في الأكشن إلزامية واختيار واحد وبتعرض كل أجهزة الحساب، فالفلو الواحد بيبعت من جهاز
  مختلف في كل نود. واتقاس: تشغيل واحد بعت من جهازين مختلفين في نفس الوقت، والمستقبل شاف محادثتين
  منفصلتين، واحدة لكل رقم مُرسل.
- مفيش اختيار اتصال على مستوى الفلو: الاتصال خاصية في كل نود. ولو عندك حسابين Whats360 متصلين،
  الاتنين بيظهروا في لوحة النود، بس الاتصال المحفوظ بيتحدد لكل نود على حدة.
- النود ما بتستقبلش. التريجر بس هو اللي بيستقبل، وكل فلو بيبدأ بتريجر.

## تجيب رابط الويب هوك إزاي

الرابط اللي المتجر أو السيرفر بيبعت عليه هو رابط التريجر نفسه، والتريجر هو اللي بيطلعه، مش أي أكشن:

1. ضيف التريجر للفلو (New Incoming Message، أو تريجر ويب هوك عام).
2. انسخ رابط الويب هوك اللي بتظهره الخطوة.
3. في Whats360 افتح **Webhooks** من القائمة الشمال، اضغط **New**، اختار حدث **Incoming message**،
   الصق الرابط، احفظ، وشغّل الويب هوك من مفتاح **Activate**.
4. ابعت حدث تجريبي، وشغّل الفلو مرة علشان تشوف الحمولة اللي النود الجاية هتقراها.

خانة `hookurl` في Whats360 بتسجّل عنوان بس؛ ما بتمررش أحداث. فرابط whats360.live ما ينفعش يبقى
بديل للتريجر، وWhats360 ما بيبعتش توقيع ولا هيدر سري، فاعتبر كل حمولة ويب هوك بيانات، مش إثبات
مصدر.

## اللي جوه التطبيق

**السبع اللي بتبني بيهم الفلو** (شوف [node-map-ar.md](node-map-ar.md)): New Incoming Message،
Whats360 Order Alert، Send Text Message، Send Image، Send Video، Send Audio، Send Document.

**أكشنات الحملات:** Create Campaign، Add Campaign Recipients، Start Campaign، Pause Campaign،
Resume Campaign، Stop Campaign، Delete Campaign، List Campaigns، Get Campaign Status. الإرسال
الجماعي هنا: إرسال الحملة متباعد من ناحية Whats360، وAdd Campaign Recipients بياخد القايمة كلها
في نداء واحد.

**أكشنات الأجهزة:** Create Device، Connect Device، Disconnect Device، Delete Device، List Devices،
Get Device Status، Get Device QR Code.

**الخيارات المرقمة:** Send Numbered Options (أكشن) وNumbered Option Reply (تريجر)، وكمان Match
Numbered Reply اللي بيطابق الرد على خريطة كلمات.

**تريجرات تانية:** Outgoing Message Sent، Message Send Failed، Subscription Ending،
Numbered Option Reply.

## القاعدة اللي لازم تقراها قبل ما تبني

> ⚠️ إرسال فردي: رقم واحد ورسالة واحدة. ممنوع تستخدمها لقايمة مستلمين، لأنها بتبعت ورا بعضها من غير فواصل. للإرسال الجماعي استخدم نود الحملات.
>
> ⚠️ Single send only: one recipient, one message. Do not use with a recipient list, sends fire back to back with no spacing. Use the campaign action for bulk sends.

الخمس أكشنات إرسال بتوصّل ورا بعضها من غير فواصل، والفلو بيتقطع عند 50 ثانية، ومفيش نود لوب.
فقايمة مستقبلين مكانها حملة.

## حدود معروفة

- الرد على رسالة معينة مش مدعوم: نقطة الإرسال في Whats360 ما فيهاش باراميتر رد، وكود السيرفر مقفول
  على التغيير. وخانة Quote Reference بتقتبس نص الرسالة الواردة فوق الرد، وده أقرب حاجة تسمح بيها الـAPI.
- ويب هوك Whats360 ما فيهوش توقيع ولا هيدر سري؛ استخدم `body.message.id` كحارس تكرار.
- `instance_id` غلط ما بيرجعش خطأ في API Whats360؛ ممكن يقع على جهاز تاني على نفس التوكن.
- الـ403 موثق بس كـ«limit reached (messages or requests)»؛ والتوثيق ما بيفصلش بين اشتراك منتهي
  وباكدج خلص.

## تروح فين بعد كده

| عايز إيه | اقرا |
|---|---|
| النودز والترتيب اللي بتمشي بيه | [node-map-ar.md](node-map-ar.md) |
| كل خانة في كل عنصر بمثالها | [field-reference.md](field-reference.md) |
| التريجر والخمس أكشنات خانة خانة مع جدول الربط | [incoming-message-and-send-actions-ar.md](incoming-message-and-send-actions-ar.md) |
| البلاجن بيعمل إيه في الأخطاء وحالة الاشتراك | [subscription-and-failure-signals.md](subscription-and-failure-signals.md) |
| مخططات تبنيها بالإيد | [../templates/README-ar.md](../templates/README-ar.md) |
| نودز الفلو موثقة من الأول للآخر | [../nodes](../nodes) |
