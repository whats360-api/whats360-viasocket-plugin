# تريجر New Incoming Message وأكشنات الإرسال الخمسة

إزاي حقول التريجر توصل لأكشنات الإرسال، حقل بحقل، زي ما اتأكد على البلاجن الشغال (project 20642)
برسايل واتساب حقيقية. النسخة الإنجليزية:
[incoming-message-and-send-actions.md](incoming-message-and-send-actions.md).

صفحات العناصر المولّدة من الـmanifest تفضل المرجع للمدخلات والمخرجات:
[New Incoming Message](../triggers/new_incoming_message.md)،
[Send Text Message](../actions/send_text_message.md)،
[Send Image](../actions/send_image.md)، [Send Video](../actions/send_video.md)،
[Send Audio](../actions/send_audio.md)، [Send Document](../actions/send_document.md).
الصفحة دي بتزوّد اللي الصفحة المولّدة ما تعرفش تقوله: أي حقل يتحط فين، وإيه اللي بيكسر.

---

## 1) تريجر New Incoming Message: الحقول اللي بيطلعها

التريجر ما بيضيفش حاجة وما بيغيّرش اسم حاجة. بيعرض جسم الويب هوك اللي جاي من Whats360 باسم
`body`، وهيدرز الطلب باسم `headers`.

| الحقل | مثال من رسالة واردة حقيقية | الغرض | محتاج للرد؟ |
|-------|----------------------------|-------|--------------|
| `body.message.chat_jid` | `201234567890@s.whatsapp.net` | المحادثة اللي جاية منها الرسالة؛ في محادثة فردية ده المرسل | أيوه — ده عنوان الرد |
| `body.message.sender_name` | `Whats360.live` | اسم المرسل في واتساب زي ما Whats360 استقبله | للرد المخصص، بس ممكن يكون فاضي (القسم 5) |
| `body.message.content` | `هللل` | نص الرسالة | لو هتعيده في الرد |
| `body.message.type` | `text` | `text` أو `image` أو `video` أو `audio` أو `document` | للتفريع |
| `body.message.id` | `A5807E29D9FF29CDF82E369038FCF3E5` | معرّف الرسالة من المزوّد | للتسجيل ومنع التكرار |
| `body.message.sender_jid` | `211883739074807@lid` | المرسل كمعرّف LID (خصوصية) | **مش صالح كعنوان رد** |
| `body.message.is_from_me` | `false` | اتجاه الرسالة | لتجاهل رسايلك |
| `body.message.is_group` | `false` | رسالة جروب أو لا | لمعالجة الجروبات |
| `body.message.media_url` | `""` أو رابط | رابط الملف لو الرسالة فيها ميديا | لمعالجة الميديا |
| `body.message.media_mime` | `""` أو `image/jpeg` | نوع الملف | لمعالجة الميديا |
| `body.message.source` | `""` | حقل منصة، غالبًا فاضي | نادرًا |
| `body.message.timestamp` | `2026-12-11T14:08:21Z` | وقت الرسالة ISO 8601 | للتسجيل |
| `body.phone` | `201234567890` | **رقم الجهاز المستلم**، مش رقم المرسل | لمعرفة الجهاز اللي استقبل |
| `body.instance_id` | `whats360user` | اسم الجهاز | نادرًا |
| `body.event` | `message_incoming` | اسم الحدث | للفلترة |
| `body.timestamp` | `1796998101` | وقت الحدث بالثواني | للتسجيل |
| `headers.*` | `cf-ray` و`content-type` و`cf-ipcountry` … | هيدرز POST بتاع المنصة | مش محتاجها للرد |

الجدول ده بيحسم حاجتين: الرد بيروح على `chat_jid`، و`sender_jid` معرّف مرتبط مش رقم تليفون، فمينفعش
يكون مستقبل.

---

## 2) إزاي المتغير يتربط (وإيه اللي ما بيشتغلش)

حقول الأكشن بتاخد القيمة **زي ما هي**. لو كتبت صيغة المتغير بإيدك في الحقل، بتتبعت نص:

```
Recipient: {{body.message.chat_jid}}
→ {"message":"invalid JID: unexpected number of dots in JID","status":500,"code":"ERR_BAD_RESPONSE"}
```

المتغير بيتربط من **أيقونة الربط** اللي جوه الحقل نفسه:

1. اضغط الأيقونة الصغيرة تحت يمين جوه الحقل.
2. قف على اسم خطوة التريجر (`New_Incoming_Message`).
3. قف على `message`.
4. اضغط الحقل اللي عايزه (`chat_jid` أو `sender_name` …).

فيه حاجتين في المحرر لازم تعرفهم:

- بعد الحفظ بنجاح، اللوحة ممكن تفضل بتقول `Unsaved Changes` و`This field can't be empty`. اقفل
  العقدة وافتحها تاني: لو مكتوب `Modified` يبقى الحفظ تم.
- الفلو ما بيشتغلش على الترافيك الحقيقي غير بعد **Publish → Publish** في نافذة التأكيد. الربط
  المحفوظ وغير المنشور بيفضل شغال على النسخة القديمة.

---

## 3) ربط كل أكشن

مشترك بين الخمسة: **Recipient = `body.message.chat_jid`**، مربوط بالأيقونة. ثبّت العقدة على الاتصال
والجهاز اللي عايز تبعت منه.

| الأكشن | الحقل | يتربط من | ملاحظات |
|--------|-------|----------|---------|
| Send Text Message | Recipient | `body.message.chat_jid` | عنوان الرد |
| Send Text Message | Message | نص ثابت، ممكن يحتوي `{name}` و`{phone}` | `{name}` بس لما الاسم مضمون (القسم 5) |
| Send Text Message | Contact name | `body.message.sender_name` | بيغذي `{name}` |
| Send Text Message | Contact number | `body.message.chat_jid` | بيغذي `{phone}`؛ بيظهر بصيغة JID |
| Send Image | Recipient | `body.message.chat_jid` | |
| Send Image | Media URL | رابط عام | الـAPI بينزّله بنفسه (القسم 4) |
| Send Video | Recipient | `body.message.chat_jid` | |
| Send Video | Media URL | رابط عام | نفس القاعدة |
| Send Audio | Recipient | `body.message.chat_jid` | |
| Send Audio | Media URL | رابط عام | يوصل كرسالة صوتية |
| Send Document | Recipient | `body.message.chat_jid` | |
| Send Document | Media URL | رابط عام | |

Contact name و Contact number حقول اختيارية: اضغط الزر اللي بالنص ده علشان تضيفهم للفورم، وبعدها
اربطهم زي أي حقل.

---

## 4) رابط الميديا: الـAPI هو اللي بينزّله، فلازم المضيف يسمح

العقدة بتسلّم الرابط لـWhats360 وهو اللي بينزّل الملف. أي مضيف بيرفض اللي مش متصفح بيكسر العقدة،
حتى لو نفس الرابط بيفتح عادي في المتصفح:

```
{"message":"download failed with status 403","status":400,"code":"ERR_BAD_REQUEST"}
```

اتلاحظ مع `upload.wikimedia.org` و`www.w3schools.com`. ومضيفين اشتغلوا في نفس الاختبارات:
`raw.githubusercontent.com` (صورة)، `test-videos.co.uk` (فيديو)، `download.samplelib.com` (صوت)،
`www.w3.org` (pdf). جرّب أي رابط جديد بأمر سطر أوامر عادي مش متصفح قبل ما تحطه في العقدة.

في النجاح، أكشنات الميديا بترجّع `media_url` و`media_mime` و`media_size` و`media_available`
و`media_name` (للمستندات) و`media_duration` (للصوت)، وكمان `id` و`chat_jid` و`sender_jid` و`type`
و`timestamp`.

---

## 5) فخ `{name}`

`body.message.sender_name` ممكن يكون نص فاضي لما جهة الاتصال ما عندها اسم محفوظ. عقدة الإرسال ما
بتستبدلش القيمة الفاضية، فالمتغير نفسه بيوصل للعميل. النص اللي اتسلّم فعلًا لجهة اتصال من غير اسم:

```
أهلاً {name}، تم استلام رسالتك من الرقم 201234567890@s.whatsapp.net
```

نتيجتين:

- ما تحطش `{name}` في نص بيتكلم مع عميل إلا لو الاسم مضمون. الصيغة اللي اتثبتت على الحقيقي رقم فقط:
  `أهلاً بك، تم استلام رسالتك من الرقم {phone}`.
- `{phone}` بيعرض `chat_jid` زي ما هو، فبيبقى فيه `@s.whatsapp.net`، وده مش مناسب للعميل. الحل
  النضيف حقل `sender_number` في التريجر بأرقام فقط.

---

## 6) مثال عملي (زي ما اتسلّم)

الفلو: New Incoming Message ← خمس عقد إرسال، كل المستقبلين مربوطين من `body.message.chat_jid`.

رسالة واردة حقيقية، وبعدها:

| الأكشن | النتيجة |
|--------|---------|
| Send Text Message | معرّف `3EB00A82F4B182828DDD5A`، النص `أهلاً أحمد، تم استلام رسالتك من الرقم 201234567890@s.whatsapp.net` (الاسم من `sender_name`، والرقم بصيغة JID) |
| Send Image | معرّف `3EB087F31089DA80576B58`، `image/png`، 8991 بايت |
| Send Video | معرّف `3EB06EDA7AFF5E0EA6C3C6`، `video/mp4`، 991017 بايت |
| Send Audio | معرّف `3EB019DD327E691B2F9D86`، `audio/ogg; codecs=opus`، 29372 بايت، 7 ثواني |
| Send Document | معرّف `3EB0DCDD3C5C996A4B4004`، `dummy.pdf`، `application/pdf`، 13264 بايت |

مع جهة اتصال `sender_name` بتاعها فاضي، نفس الفلو سلّم `{name}` حرفيًا، وده سبب إن الصيغة المنشورة
رقم فقط.
