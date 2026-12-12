# مخطط: من Order Alert للمُرسل (Whats360 على ViaSocket)

مخطط لـViaSocket · النسخة الإنجليزية: [from-order-alert-to-sender.md](from-order-alert-to-sender.md) ·
شرح القوالب والمخططات هنا: [README-ar.md](README-ar.md)

> ⚠️ إرسال فردي: رقم واحد ورسالة واحدة. ممنوع تستخدمها لقايمة مستلمين، لأنها بتبعت ورا بعضها من غير فواصل. للإرسال الجماعي استخدم نود الحملات.
>
> ⚠️ Single send only: one recipient, one message. Do not use with a recipient list, sends fire back to back with no spacing. Use the campaign action for bulk sends.

الفلو المرجعي: المتجر بيبعت الطلب على ويب هوك، ونود Whats360 Order Alert بتحوّل الحمولة للقيم اللي
الإرسال محتاجها، وخمس عقود إرسال بتبعت نص وصورة وفيديو وصوت ومستند لنفس العميل. والجهاز المُرسل
بيتحدد في كل عقدة إرسال لوحدها، مش مرة واحدة للفلو، فالفلو الواحد يقدر يبعت من جهازين على نفس الحساب.

المخطط ده ما فيهوش مفاتيح API ولا معرّفات اتصال ولا معرّفات أجهزة ولا أرقام حقيقية. كل بلاسهولدر
مقصود إنه واضح إنه وهمي: `201030741766` للرقم، و`ab12cd34ef56` لمعرّف الجهاز، و`store-2` لاسم الجهاز.

---

## اللي هتبنيه

ترتيب العقد، زي التشغيل المرجعي بالظبط:

1. تريجر ويب هوك (ViaSocket، أو Whats360 > Whats360 Webhook)
2. Whats360 Order Alert
3. Send Text Message
4. Send Image
5. Send Video
6. Send Audio
7. Send Document

تريجر واحد، ونود مترجمة واحدة، وخمس عقود إرسال. الخمس عقود إخوات بعد نود Order Alert، وكلهم بياخدوا
نفس المستقبل.

---

## العقدة 1 — تريجر الويب هوك

* الاتصال: **مفيش.** Whats360 Webhook فيه مفيش كونكشن، مفيش جهاز، ومفيش خانة حساب.
* انسخ **Webhook URL** اللي Whats360 Webhook بيعرضه. في Whats360، على **Webhooks**، اعمل الصف باتجاه
  **إرسال بيانات (عند الإرسال)**، الصق الرابط، علّم على **رسالة واردة**، احفظ، وبعدها فعّل الصف. الصف
  ده هو اللي بيربط الحساب؛ النود مش بتقدر تختار حساب. كل العناوين بالترتيب:
  [Whats360 Webhook](../docs/triggers/new_incoming_message.md).
* انسخ **Webhook URL** اللي بتظهره الخطوة وادّيها للمتجر على حدث إنشاء الطلب.

Whats360 Webhook هو اللي بيستقبل؛ نود Order Alert ما بتستقبلش. و`hookurl` في Whats360 بيسجّل عنوان بس وما
بيمررش أحداث، فالرابط اللي المتجر بياخده هو رابط Whats360 Webhook دايمًا.

---

## العقدة 2 — Whats360 Order Alert

* الاتصال: **اختار اتصال Whats360 بتاعك**
* القالب: `shopify` أو `woocommerce`، أو `custom` لو حمولة المتجر بأسماء خاصة بيه
* Source data: اربط جسم الطلب اللي جاي من Whats360 Webhook هنا
* Message: `Order {{order}} for {{name}} is confirmed, total {{total}} EGP.`
* Media path: خانة الحمولة اللي فيها رابط الفاتورة أو البوليصة، مثلاً `$.invoice_url`

اللي بتسلّمه للخمس عقود:

| المخرج | مثال | بيروح فين |
|---|---|---|
| `phone` | `201030741766` | خانة Chat ID في كل عقدة إرسال |
| `name` | `Ahmed` | جوه `{{name}}`، ومتملي في `message` خلاص |
| `message` | `Order 1042 for Ahmed is confirmed, total 540.00 EGP.` | خانة الرسالة في Send Text، والتعليق في عقود الميديا |
| `media_url` | `https://example.com/invoice-1042.pdf` | خانة الرابط في عقود الميديا |
| `media_type` | `document` | بتقولك تستخدم أنهي عقدة ميديا |

خانات المسارات التلاتة بتاخد JSONPath أو قيمة محلولة خلاص. ولو المحرر حوّل المسار المكتوب لشريحة
متغير، اربط القيمة نفسها بدل المسار: ده اللي الشكل التاني موجود علشانه.

---

## العقد 3 إلى 7 — الخمس أكشنات إرسال

مشترك في الخمسة:

* الاتصال: **اختار اتصال Whats360 بتاعك**
* الجهاز: **اختار جهازك في كل عقدة لوحدها.** ده هو المقصود بالشكل ده: عقدتين إرسال يقدروا يبعتوا من
  جهازين مختلفين على نفس الحساب في نفس التشغيل، والمستقبل بيشوف محادثة لكل رقم مُرسل.
* Chat ID: مربوط من `phone` بتاع نود Order Alert

عقدة عقدة:

| العقدة | الخانة | مربوطة من |
|---|---|---|
| Send Text Message | Message | Order Alert > `message` |
| Send Image | Image URL | Order Alert > `media_url` |
| Send Image | Caption | Order Alert > `message` |
| Send Video | Video URL | Order Alert > `media_url` |
| Send Video | Caption | Order Alert > `message` |
| Send Audio | Audio URL | Order Alert > `media_url` |
| Send Document | Document URL | Order Alert > `media_url` |
| Send Document | Caption | Order Alert > `message` |

Send Audio مالوش خانة تعليق، فبيشيل الصوت بس؛ ولو العميل المفروض يقرا نص الطلب كمان، النص ده مكانه
عقدة Send Text Message.

روابط الميديا لازم تكون روابط عامة Whats360 يقدر يجيبها. والرابط اللي ورا تسجيل دخول بيفشل عند عقدة
الميديا.

---

## التشغيل المرجعي أثبت إيه

الفلو اللي المخطط ده بيوصفه اشتغل أخضر في تشغيل واحد يوم 2026-12-11 الساعة 19:05: الست خطوات في
مرة واحدة، بالترتيب ده، في 4.3 ثانية. وSend Text وSend Video خرجوا من جهاز، وSend Image وSend Audio
وSend Document من جهاز تاني، كلهم لنفس المستقبل، وصندوق الوارد عند المستقبل عرض محادثتين منفصلتين،
واحدة لكل رقم مُرسل. ده بالظبط معنى إن الجهاز بيتحدد في كل عقدة مش مرة واحدة للفلو.

---

## قبل ما تعتمد عليه

- الخمس عقود بتوصّل ورا بعضها من غير فواصل، والفلو بيتقطع عند 50 ثانية. الشكل ده لطلب واحد في المرة.
  والقايمة مكانها حملة.
- لو المستقبل هو نفس رقم الجهاز اللي بيبعت، الرسالة بتروح لشات الحساب مع نفسه، مش لعميل.
- كل أكشنات الإرسال بتقول الفشل في نفس الرسالة: كود HTTP ونص السيرفر زي ما هو. والـ`403` معناها
  «limit reached (messages or requests)» بس.

---

## المصادر

- [صفحة نود Order Alert](../docs/actions/whats360_order_alert.md) — كل خانة، والمخرجات، ورسايل الخطأ
  الستة، وسلوك المسارات في V4.
- [خريطة النودز](../docs/reference/node-map-ar.md) — مكان السبع نودز وإيه اللي كل واحدة بتسلّمه.
- ViaSocket، إنشاء قالب ومشاركته:
  https://viasocket.com/help/workflow/managing-workflows-1/create-and-share-a-template
