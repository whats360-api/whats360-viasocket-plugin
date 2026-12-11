# تريجر Whats360 Webhook وأكشنات الإرسال الخمسة

إزاي حقول Whats360 Webhook توصل لأكشنات الإرسال: أي حقل يتحط فين، وإزاي الربط بيشتغل، وإيه اللي بيكسر.
النسخة الإنجليزية: [incoming-message-and-send-actions.md](incoming-message-and-send-actions.md).

**كل حاجة مكانها فين.** [field-reference.md](field-reference.md) هو المرجع لوصف الحقول: كل مدخل في
كل أكشن وتريجر، باسمه الظاهر ومفتاحه وهل هو مطلوب ووظيفته. صفحات العناصر المولّدة هي مرجع المدخلات
والمخرجات ([Whats360 Webhook](../triggers/new_incoming_message.md)،
[Send Text Message](../actions/send_text_message.md)، [Send Image](../actions/send_image.md)،
[Send Video](../actions/send_video.md)، [Send Audio](../actions/send_audio.md)،
[Send Document](../actions/send_document.md)). والصفحة دي مسؤولة عن مستوى الفلو: حقول مخرجات
Whats360 Webhook كمصدر للربط، وقاعدة الربط، وقاعدة رابط الميديا، والفخين.

<!-- hand-added warning, keep it if this page is regenerated -->
> ⚠️ إرسال فردي: رقم واحد ورسالة واحدة. ممنوع تستخدمها لقايمة مستلمين، لأنها بتبعت ورا بعضها من غير فواصل. للإرسال الجماعي استخدم نود الحملات.
>
> ⚠️ Single send only: one recipient, one message. Do not use with a recipient list, sends fire back to back with no spacing. Use the campaign action for bulk sends.

---

## 1) حقول مخرجات Whats360 Webhook كمصدر للربط

Whats360 Webhook ما بيضيفش حاجة وما بيغيّرش اسم حاجة. بيعرض جسم الويب هوك من Whats360 باسم `body`، وهيدرز
الطلب باسم `headers`. المرجع `field-reference.md` بيغطي مدخلات الأكشنات مش مخرجات Whats360 Webhook، عشان
كده الحقول اللي فلو الرد بيربطها موجودة هنا.

| الحقل | مثال من رسالة واردة حقيقية | يستخدم في الربط إمتى |
|-------|----------------------------|-----------------------|
| `body.message.chat_jid` | `201234567890@s.whatsapp.net` | عنوان الرد: في محادثة فردية ده المرسل، وفي الجروب ده معرّف الجروب بينتهي بـ`@g.us` |
| `body.message.is_group` | `false` | `true` لرسالة جروب، و`false` لمحادثة فردية |
| `body.message.sender_name` | `Whats360.live` | اسم المرسل في واتساب؛ ممكن يكون نص فاضي (القسم 5) |
| `body.message.content` | `هللل` | نص الرسالة الواردة |
| `body.message.type` | `text` | `text` أو `image` أو `video` أو `audio` أو `document` — للتفريع |
| `body.message.id` | `A5807E29D9FF29CDF82E369038FCF3E5` | معرّف الرسالة، للتسجيل ومنع التكرار |
| `body.message.media_url` و`body.message.media_mime` | `""` أو رابط / `image/jpeg` | ميديا الرسالة الواردة |
| `body.message.sender_jid` | `<lid>@lid` | **مش عنوان رد** — معرّف LID مش رقم تليفون |
| `body.phone` | `201234567890` | **رقم الجهاز المستلم**، مش رقم المرسل |

نتيجتين بيحددوا أغلب الفلوهات: الرد بيروح على `chat_jid`، و`sender_jid` مينفعش يكون مستقبل.

رسالة الجروب بنفس الشكل. `body.message.is_group` بـ`true`، و`body.message.chat_jid` معرّف الجروب
بينتهي بـ`@g.us`، و`body.message.sender_jid` معرّف `@lid` وجنبه `sender_name`: **مفيش رقم هاتف للمرسل
بييجي مع رسالة الجروب.** والمنشن مش مدعوم في أكشنات الإرسال (مفيش خانة ولا باراميتر في الـAPI)،
والإرسال جوه جروب لسه ما اتأكدش على الـAPI. الدليل على صفحة التريجر:
[../triggers/new_incoming_message.md](../triggers/new_incoming_message.md#group-messages--رسائل-الجروبات).

---

## 2) إزاي المتغير يتربط (وإيه اللي ما بيشتغلش)

حقول الأكشن بتاخد القيمة **زي ما هي**. لو كتبت صيغة المتغير بإيدك في الحقل، بتتبعت نص:

```
Recipient: {{body.message.chat_jid}}
→ {"message":"invalid JID: unexpected number of dots in JID","status":500,"code":"ERR_BAD_RESPONSE"}
```

المتغير بيتربط من **أيقونة الربط** اللي جوه الحقل نفسه:

1. اضغط الأيقونة الصغيرة تحت يمين جوه الحقل.
2. قف على اسم خطوة Whats360 Webhook (`New_Incoming_Message`).
3. قف على `message`.
4. اضغط الحقل اللي عايزه (`chat_jid` أو `sender_name` …).

فيه حاجتين في المحرر لازم تعرفهم:

- بعد الحفظ بنجاح، اللوحة ممكن تفضل بتقول `Unsaved Changes` و`This field can't be empty`. اقفل
  العقدة وافتحها تاني: لو مكتوب `Modified` يبقى الحفظ تم.
- الفلو ما بيشتغلش على الترافيك الحقيقي غير بعد **Publish → Publish** في نافذة التأكيد. الربط
  المحفوظ وغير المنشور بيفضل شغال على النسخة القديمة.

---

## 3) ربط كل أكشن

ربط فقط — وصف كل حقل موجود في [field-reference.md](field-reference.md).

| الأكشن | الحقل | يتربط من |
|--------|-------|----------|
| Send Text Message | Recipient | `body.message.chat_jid` |
| Send Text Message | Message | نص ثابت، ممكن يحتوي `{name}` و`{phone}` |
| Send Text Message | Contact name | `body.message.sender_name` |
| Send Text Message | Contact number | `body.message.chat_jid` |
| Send Image | Recipient | `body.message.chat_jid` |
| Send Image | Image URL | رابط عام (القسم 4) |
| Send Video | Recipient | `body.message.chat_jid` |
| Send Video | Video URL | رابط عام (القسم 4) |
| Send Audio | Recipient | `body.message.chat_jid` |
| Send Audio | Audio URL | رابط عام (القسم 4) |
| Send Document | Recipient | `body.message.chat_jid` |
| Send Document | Document URL | رابط عام (القسم 4) |

Contact name و Contact number حقول اختيارية: ضيفهم بالزر بتاعهم قبل الربط.

---

## 4) رابط الميديا: الـAPI هو اللي بينزّله، فلازم المضيف يسمح

العقدة بتسلّم الرابط لـWhats360 وهو اللي بينزّل الملف. أي مضيف بيرفض اللي مش متصفح بيكسر العقدة،
حتى لو نفس الرابط بيفتح عادي في المتصفح:

```
{"message":"download failed with status 403","status":400,"code":"ERR_BAD_REQUEST"}
```

اتلاحظ مع `upload.wikimedia.org` و`www.w3schools.com`. ومضيفين اشتغلوا في نفس الاختبارات:
`raw.githubusercontent.com` (صورة)، `test-videos.co.uk` (فيديو)، `download.samplelib.com` (صوت)،
`www.w3.org` (pdf). جرّب أي رابط جديد بأمر سطر أوامر عادي مش متصفح قبل ما تحطه في العقدة. وفي
النجاح أكشنات الميديا بترجّع `media_url` و`media_mime` و`media_size` و`media_available` و`media_name`
(للمستندات) و`media_duration` (للصوت)، وكمان `id` و`chat_jid` و`sender_jid` و`type` و`timestamp`.

---

## 5) الفخين

**`{name}` بيوصل للعميل لما الاسم فاضي.** `body.message.sender_name` ممكن يكون نص فاضي، وعقدة
الإرسال ما بتستبدلش القيمة الفاضية، فالمتغير نفسه بيتسلّم:

```
أهلاً {name}، تم استلام رسالتك من الرقم 201234567890@s.whatsapp.net
```

خلي النص اللي بيكلم العميل رقم فقط إلا لو الاسم مضمون؛ الصيغة اللي اتثبتت على الحقيقي
`أهلاً بك، تم استلام رسالتك من الرقم {phone}`.

**`{phone}` بيظهر بصيغة JID.** بيتغذى من `chat_jid`، فوصل `201234567890@s.whatsapp.net`، وده مش
مناسب للعميل. الحل النضيف حقل `sender_number` في Whats360 Webhook بأرقام فقط.

---

## 6) مثال عملي (زي ما اتسلّم)

الفلو: Whats360 Webhook ← خمس عقد إرسال، كل المستقبلين مربوطين من `body.message.chat_jid`.

| الأكشن | النتيجة |
|--------|---------|
| Send Text Message | معرّف `3EB00A82F4B182828DDD5A`، النص `أهلاً أحمد، تم استلام رسالتك من الرقم 201234567890@s.whatsapp.net` (الاسم من `sender_name`، والرقم بصيغة JID) |
| Send Image | معرّف `3EB087F31089DA80576B58`، `image/png`، 8991 بايت |
| Send Video | معرّف `3EB06EDA7AFF5E0EA6C3C6`، `video/mp4`، 991017 بايت |
| Send Audio | معرّف `3EB019DD327E691B2F9D86`، `audio/ogg; codecs=opus`، 29372 بايت، 7 ثواني |
| Send Document | معرّف `3EB0DCDD3C5C996A4B4004`، `dummy.pdf`، `application/pdf`، 13264 بايت |

مع جهة اتصال `sender_name` بتاعها فاضي، نفس الفلو سلّم `{name}` حرفيًا، وده سبب إن الصيغة المنشورة
رقم فقط.
