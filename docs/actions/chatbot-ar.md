# الشات بوت / Chatbot

شغّال على ترigger الويب هوك بتاع Whats360، ومن غيره مش بيعمل حاجة.

Runs on the Whats360 Webhook trigger and does nothing without it.

---

## بيعمل إيه

بيرد على رسالة واتساب مباشرة بقاعدة كلمات مفتاحية، من جهاز Whats360 تختاره. نفس محرك نود
جروب سندر بس على المحادثات المباشرة: من غير متغيرات جروبات، ومن غير mention، وأول قاعدة
بتطابق هي اللي بترد.

الفلو نودين: تريجر Whats360 Webhook والنود دي. مش محتاج نود تالتة، ومفيش إرسال من غير رسالة
واردة.

## امتى تستخدمه

جوه flow الترigger بتاعه ويب هوك Whats360، على رسالة واردة في محادثة مباشرة. وجّه صف الويب
هوك على الـflow وخلي الصف على "رسالة واردة" بس.

## الخانات

| الخانة | مطلوبة | بتتحط فيها إيه |
| --- | --- | --- |
| الاتصال / Using Connection | آه | حساب Whats360. اختاره الأول، والجهاز بييجي منه. |
| الجهاز / Device (Instance ID) | آه | قايمة منسدلة بيجيبها الاتصال من `GET https://whats360.live/api/v1/instances` بالتوكن بتاعه، فبتوري أجهزة الاتصال ده بس. اختار من القايمة. |
| jid المحادثة / Chat jid | آه | اربطها من الترigger: `body.message.chat_jid`. |
| الرسالة الواردة / Incoming message | آه | اربطها من الترigger: `body.message.content`. |
| الردود بالكلمات المفتاحية | آه | قاعدة في كل سطر، تحت. |
| نوع الرد الافتراضي | لا | `text` لو فاضية. |
| لينك الميديا | لا | بيتستخدم لو نوع الرد الافتراضي ميديا. |
| اسم الكونتاكت / رقمه | لا | بيملوا `{name}` و`{phone}`. |
| الاقتباس / Quote | لا | نص مقتبس بيتحط قبل الرد. |
| is_from_me | لا | خانة حماية. اربط فيها `is_from_me` من الترigger. لو بقت true النود بيرجع من غير ما يبعت، فالـflow مش بيرد على رسايله هو. |

## القواعد

قاعدة في كل سطر:

```
الكلمات (بفاصلة إنجليزي) | طريقة المطابقة | الرد | نوع الرد (اختياري) | لينك الملف (اختياري)
```

- طرق المطابقة: `يحتوي` (الافتراضي)، `كلمة`، `يساوي`. والإنجليزي `contains` و`word` و`equals` شغالين برضه.
- تطبيع عربي: التشكيل، التطويل، أشكال الألف، الياء والألف المقصورة، التاء المربوطة.
- مطابقة في الاتجاهين، تجاهل كلمات الوقف، حد أدنى 3 حروف، وأول قاعدة بتطابق هي اللي بترد.
- أنواع الرد: نص، صورة، ملف، صوت، فيديو. النوع بيتحدد من امتداد اللينك وتقدر تجبره في القاعدة.
- المتغيرات: `{name}`، `{phone}`، `{message}`.

## Proven success path / طريقة النجاح المثبتة

**Exact setup**
1. Trigger: Whats360 Webhook on the device that receives the messages.
2. Chat jid: map `body.message.chat_jid` from the trigger into the node's jid field. Never type a number there.
3. Device: the same device that received the message, the one the webhook row points at.
4. One keyword rule at minimum, with its reply text.

**Values that worked**
- jid = `{{body.message.chat_jid}}`
- device = the device that received the message
- reply = plain text, no placeholders required

**Fields that break it**
- A typed number in the jid field: the literal is sent as the JID and the API answers `invalid jid`.
- `sender_jid` used as the recipient: it is a LID (`...@lid`), not a phone number.
- A device other than the one that received the message: the reply leaves from a different number, in a different thread.
- An empty jid: the node has nowhere to send and the run fails.

**Evidence**: confirmed in the 2026-12-12 test run; the flow `scri426dppHd` run at 15:27 shows the trigger event carrying `body.message.chat_jid` into the node and the reply going out from the receiving device. The rule that matters: the reply goes back to the conversation the message came from, from the device that received it.

**الإعداد الصح**: التريجر Whats360 Webhook على الجهاز اللي بيستقبل الرسايل. خانة jid بتاخد `body.message.chat_jid` من التريجر، وممنوع تكتب رقم بإيدك فيها. الجهاز هو نفسه الجهاز اللي استقبل الرسالة. والقاعدة فيها كلمة مفتاحية واحدة على الأقل ومعاها نص الرد.

**القيم اللي اشتغلت**: jid = `{{body.message.chat_jid}}`، والجهاز هو المستقبل، والرد نص عادي.

**حقول بتكسر النود**: رقم مكتوب بإيد في خانة jid (الـAPI بيرد `invalid jid`)؛ استخدام `sender_jid` كمستقبل (ده LID مش رقم)؛ جهاز مختلف عن اللي استقبل (الرد بيطلع من رقم تاني وفي محادثة تانية)؛ jid فاضي (مفيش مكان يتبعت له).

**الدليل**: مؤكد في تجربة 2026-12-12؛ تشغيل الفلو `scri426dppHd` الساعة 15:27 بيوري الحدث الوارد وهو بيدخل `body.message.chat_jid` على النود، والرد طالع من الجهاز اللي استقبل. القاعدة: الرد بيرجع على نفس المحادثة اللي جاية منها الرسالة، ومن نفس الجهاز اللي استقبلها.

## الناتج

رد Whats360 بعد الإرسال، وفيه message id.

## اختيار الجهاز

الاتصال بيحدد حساب Whats360. خانة الجهاز قايمة منسدلة بيجيبها الاتصال من
`GET https://whats360.live/api/v1/instances` بالتوكن بتاعه، فبتوري أجهزة الاتصال ده بس.
اتصال بيرجع 3 أجهزة واتصال تاني بيرجع جهاز واحد؛ القايمة بتتبع الاتصال مش الـflow.

اختار الاتصال الأول وبعدين الجهاز من القايمة اللي بيوريها. لو حطيت ID جهاز من اتصال تاني
هيرجع `instance not found`، وده أشهر خطأ على النود دي. مش كل الـIDs بتبقى على شكل
`device_xxx`، ممكن حساب يكون فيه جهاز الـID بتاعه اسم الحساب نفسه.

## تحذير في اللوحة

اللوحة بترسم الخانات من `metaData` المحفوظة في البلوك، والـruntime بيقرا من
`used_variables`. ممكن الاتنين يختلفوا. لو فتحت النود ولقيت خانة الجهاز فاضية أو القواعد
فاضية والـflow شغال، متضغطش Save: القيم الفاضية هتتكتب فوق الشغالة والنود هيبطّل يرد.
اعمل reload للـflow واتأكد إن الخانات مليانة الأول.

## أخطاء شائعة

| الخطأ | معناه | الحل |
| --- | --- | --- |
| `instance not found` | الجهاز مش بتاع الاتصال اللي اخترته. | اختار الجهاز من قايمة الاتصال اللي بيملكه. |
| 500 والرسالة بتقول إن الرقم مفتحش محادثة مع الجهاز | الرقم جديد على الجهاز ده. | ابعت رسالة واحدة من الموبايل للرقم بتاع الجهاز الأول، وبعدين جرّب تاني. |
| `Chat jid is required` | ربط الـjid طالع فاضي. | راجع بيانات الترigger والربط على خانة jid. |
| `Device is required` | خانة الجهاز فاضية. | املاها من قايمة أجهزة الاتصال. |

## مش موجود هنا

`Order Alert` ملهاش خانة جهاز وبتشتغل على الجهاز الافتراضي بتاع الحساب، فمتوثقهاش كإنها
بتاخد جهاز.

## مثال قواعد

```
السعر, اسعار | كلمة | السعر في الرسالة اللي تحت
السلام عليكم | وعليكم السلام ورحمة الله وبركاته
شحن | كلمة | الشحن من 3 لـ 5 أيام، وده ملف التفاصيل | ملف | <url>
صورة | كلمة | صورة المنتج | صورة | <url>
استرجاع | كلمة | خلال 14 يوم من الاستلام | صوت | <url>
```

اللينكات دي مكانات، لازم تتحول للينكات الحقيقية قبل النشر.
