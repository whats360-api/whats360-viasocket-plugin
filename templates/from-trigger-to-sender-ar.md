# مخطط: من Whats360 Webhook للمُرسل (Whats360 على ViaSocket)

مخطط لـViaSocket · النسخة الإنجليزية: [from-trigger-to-sender.md](from-trigger-to-sender.md) ·
شرح القوالب والمخططات هنا: [README-ar.md](README-ar.md)

> ⚠️ إرسال فردي: رقم واحد ورسالة واحدة. ممنوع تستخدمها لقايمة مستلمين، لأنها بتبعت ورا بعضها من غير فواصل. للإرسال الجماعي استخدم نود الحملات.
>
> ⚠️ Single send only: one recipient, one message. Do not use with a recipient list, sends fire back to back with no spacing. Use the campaign action for bulk sends.

فلو مرجعي: رسالة واتساب توصل، والفلو يرد على نفس المحادثة بنص وصورة وفيديو وصوت ومستند.

المخطط ده ما فيهوش مفاتيح API ولا معرّفات اتصال ولا معرّفات أجهزة ولا أرقام تليفون حقيقية. وأي مكان
محتاج اتصال أو رقم، اختار بتاعك.

---

## اللي هتبنيه

ترتيب العقد:

1. Trigger — Whats360 Webhook (Whats360)
2. Send Text Message (Whats360)
3. Send Image (Whats360)
4. Send Video (Whats360)
5. Send Audio (Whats360)
6. Send Document (Whats360)

الخمس عقود بيتبعوا Whats360 Webhook في سلسلة واحدة. مفيش خطوة JS ولا خطوة تحليل.

---

## العقدة 1 — Whats360 Webhook

* الأكشن: Whats360 > Whats360 Webhook
* الاتصال: **مفيش.** النود فيها مفيش كونكشن، مفيش جهاز، ومفيش خانة حساب، ومش بتطلب مفتاح. متدورش على
  قايمة منسدلة فيها؛ مفيش.
* النود بتعمل رابط الويب هوك بتاعها لوحدها. الحساب بيتحدد من ناحية Whats360، من صف الويب هوك اللي
  بيبعت على الرابط ده، فالخطوة اليدوية دي إجبارية وبالترتيب ده:
  1. انسخ **Webhook URL** اللي الخطوة بتعرضه.
  2. في Whats360 افتح **Webhooks** (`whats360.live/user/webhooks`)؛ فورم **إنشاء ويب هوك جديد** في أول
     الصفحة.
  3. املأ **اسم الويب هوك** بأي اسم تعرفه.
  4. سيب الاتجاه على **إرسال بيانات (عند الإرسال)**.
  5. الصق الرابط في **URL**.
  6. تحت **أنواع الأحداث** علّم على **رسالة واردة** بس.
  7. سيب **Secret (اختياري - للتحقق من مصدر الطلبات)** فاضي.
  8. احفظ الصف، وبعدها فعّله من سويتش التفعيل بتاعه. الصف بيبان مفعّل.
  9. ابعت رسالة واتساب على الجهاز: رَن بيظهر في سجل تشغيل الفلو.

  الجهاز اللي بيستقبل هو جهاز الحساب اللي بيملك صف الويب هوك ده. مفيش حاجة في النود دي بتختاره.
* ViaSocket بيديك رابط ويب هوك للفلو ده. سجّله في لوحة Whats360 تحت Webhooks: الاتجاه "send data"،
  والحدث "incoming message" بس.

الحقول اللي هتستخدمها بعدين:

| الحقل | الاستخدام |
|-------|-----------|
| `body.message.chat_jid` | عنوان الرد |
| `body.message.sender_name` | اسم المرسل في واتساب (ممكن يكون فاضي) |
| `body.message.content` | نص الرسالة الواردة |
| `body.message.type` | text / image / audio ... |
| `body.message.id` | معرّف الرسالة من المزوّد، للتسجيل |
| `body.message.sender_jid` | معرّف LID، **مش** عنوان رد |
| `body.message.media_url` و`media_mime` | ميديا الرسالة الواردة |
| `body.phone` و`body.instance_id` | الجهاز المستلم، مش المرسل |

---

**رسائل الجروبات.** نفس التريجر بيوصّلها: `body.message.is_group` بـ`true`، و`body.message.chat_jid`
معرّف الجروب بينتهي بـ`@g.us`، فالردود الخمسة بتوصل جوه الجروب. والمرسل بييجي كمعرّف `@lid` مع اسم
عرض ومن غير رقم هاتف. المنشن مش مدعوم، والإرسال جوه جروب لسه ما اتأكدش على الـAPI.

---

## العقود 2 إلى 6 — أكشنات الإرسال الخمسة

مشترك بين الخمسة:

* الاتصال: **اختار اتصال Whats360 بتاعك**
* الجهاز: **اختار جهازك** (اللي هيبعت)
* المستقبل (Recipient): مربوط من `body.message.chat_jid` من أيقونة الربط اللي جوه الحقل
* ما تكتبش المتغير بإيدك في الحقل. `{{body.message.chat_jid}}` المكتوب بيتسلّم نص، والـAPI بيرد
  `invalid JID: unexpected number of dots in JID`.

| العقدة | الأكشن | الحقل | القيمة |
|--------|--------|-------|--------|
| 2 | Send Text Message | Recipient | مربوط: `body.message.chat_jid` |
| 2 | Send Text Message | Message | `أهلاً بك، تم استلام رسالتك من الرقم {phone}` |
| 2 | Send Text Message | Contact name (اختياري) | مربوط: `body.message.sender_name` |
| 2 | Send Text Message | Contact number (اختياري) | مربوط: `body.message.chat_jid` |
| 2 | Send Text Message | Quote Reference | سيبه فاضي إلا لو عايز رد مقتبس |
| 3 | Send Image | Recipient | مربوط: `body.message.chat_jid` |
| 3 | Send Image | Image URL | رابط صورة عام أي فيتشر يقدر ينزّله |
| 4 | Send Video | Recipient | مربوط: `body.message.chat_jid` |
| 4 | Send Video | Video URL | رابط فيديو عام |
| 5 | Send Audio | Recipient | مربوط: `body.message.chat_jid` |
| 5 | Send Audio | Audio URL | رابط صوت عام |
| 6 | Send Document | Recipient | مربوط: `body.message.chat_jid` |
| 6 | Send Document | Document URL | رابط مستند عام |

روابط ميديا متأكد إنها شغالة (الـAPI بينزّل الملف بنفسه، فلازم المضيف يسمح لغير المتصفح):

* صورة: `https://raw.githubusercontent.com/github/explore/main/topics/python/python.png`
* فيديو: `https://test-videos.co.uk/vids/bigbuckbunny/mp4/h264/360/Big_Buck_Bunny_360_10s_1MB.mp4`
* صوت: `https://download.samplelib.com/mp3/sample-3s.mp3`
* مستند: `https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf`

مضيفين بيرجعوا `download failed with status 403`: `upload.wikimedia.org` و`www.w3schools.com`.

---

## إزاي تربط حقل (الجزء اللي الناس بتغلط فيه)

1. اضغط الأيقونة الصغيرة تحت يمين جوه الحقل.
2. قف على اسم خطوة Whats360 Webhook.
3. قف على `message`.
4. اضغط الحقل اللي عايزه.

بعد الحفظ، اللوحة ممكن تفضل بتقول `Unsaved Changes` و`This field can't be empty`. اقفل العقدة
وافتحها تاني: لو مكتوب `Modified` يبقى الحفظ تم.

---

## النشر

حفظ العقدة مش كفاية. اضغط **Publish** في الشريط العلوي وأكّد في النافذة. قبل كده، الترافيك الحقيقي
شغال على النسخة القديمة.

---

## مثال عملي (من التشغيل التجريبي الخاص)

رسالة نصية واردة حقيقية، والفلو رد في نفس المحادثة:

* رد نصي، معرّف `3EB00A82F4B182828DDD5A`، النص اللي اتسلّم:
  `أهلاً أحمد، تم استلام رسالتك من الرقم <recipient>@s.whatsapp.net`
* صورة، معرّف `3EB087F31089DA80576B58`، `image/png`، 8991 بايت
* فيديو، معرّف `3EB06EDA7AFF5E0EA6C3C6`، `video/mp4`، 991017 بايت
* صوت، معرّف `3EB019DD327E691B2F9D86`، `audio/ogg; codecs=opus`، 29372 بايت، 7 ثواني
* مستند، معرّف `3EB0DCDD3C5C996A4B4004`، `application/pdf`، 13264 بايت

درسّين من التشغيل ده:

* `sender_name` ممكن يوصل نص فاضي. ولما يكون فاضي، المتغير **ما بيتبدلش** و`{name}` بيوصل للعميل
  حرفيًا. خلي النص اللي بيكلم العميل رقم فقط إلا لو متأكد إن فيه اسم.
* `{phone}` بيظهر بصيغة JID (`<number>@s.whatsapp.net`) لأن `chat_jid` هو الرقم الوحيد اللي في
  الرسالة.

---

## إزاي الفلو يوصل لمستخدم تاني

ViaSocket ما بتوثّقش تصدير أو استيراد JSON. فيه طريقتين مدعومتين:

1. **قالب (Template)**: في قائمة الفلوهات، افتح قائمة ⋮ بتاعة الـworkflow، اختار Share وبعدها
   Create Template. بيتنشر على صفحة Templates في ViaSocket برابط تشاركه، وتقدر تلغي نشره بعدين.
   القالب بياخد الخطوات واختيارات التطبيقات وأحداثها، و**مش** بياخد الحسابات المتصلة ولا بيانات
   الفلو ولا القيم المكتوبة في الحقول. اللي بيفتحه لازم يختار اتصاله وجهازه وقيمه بنفسه.
2. **نسخ (Duplicate)**: نفس قائمة ⋮ فيها Duplicate، وبينسخ الفلو لنفس الـworkspace أو لغيره.
   الاتصالات الموجودة بالفعل في الـworkspace الوجهة بتنتقل معاه.

وبما إن قيم الحقول والاتصالات عمرها ما بتنتقل، المخطط ده يفضل أسرع طريق لمستخدم جديد حتى لو فيه
قالب منشور.

المصادر: https://viasocket.com/help/workflow/managing-workflows-1/create-and-share-a-template
وصفحة المساعدة بتاعة ViaSocket عن نسخ الفلوهات بين الـworkspaces.
