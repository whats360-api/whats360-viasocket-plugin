# نود Group Sender: إرسال جوه جروب والرد على الكلمات المفتاحية

مواصفة تصميم لنود Group Sender، مكتوبة بحيث تنفع إعادة بنائها على ViaSocket وعلى Zapier وMake وn8n
بنفس أسماء الحقول.

## بتعمل إيه

بتبعت جوه جروب واتساب من جهاز Whats360: نص أو صورة أو فيديو أو صوت أو مستند، مع منشن اختياري برقم،
واقتباس اختياري، وقائمة اختيارات مرقمة اختيارية، وردود بكلمات مفتاحية على الرسالة الواردة. وقائمة
الكلمات اللي تحت رسالة الترحيب بتتولد من نفس القواعد، كلمة في كل سطر.

## الحقول بترتيب الفورم

| الحقل | ملاحظات |
| --- | --- |
| Device | الجهاز اللي بيبعت. |
| Group ID | بالشكل `120363000000000000@g.us`. من صفحة إدارة المجموعات: دوس على اسم الجروب وخد الأرقام اللي تحته وضيف `@g.us`؛ أو اربط `message > chat_jid` من تريجر Whats360 Webhook لأنه بييجي كامل. |
| Message type | text / image / video / audio / document. |
| Text or caption | نص الرسالة، أو كابشن الصورة والفيديو والمستند. الصوت مفيش له كابشن في الـAPI، فالنص بيتبعت كرسالة تانية بعد الصوت. |
| Question / Options | اختياري. لو مليتهم، النود بتبعت قائمة مرقمة كرسالة نص واحدة بدل النص أو الكابشن. |
| Media URL | رابط مباشر. الامتدادات المقبولة: صورة jpg و png و webp، ملف pdf، صوت mp3، فيديو mp4. |
| Mention | رقم حقيقي فقط، مثال 201030741766. الـLID مش بيتحول و@all نص عادي. |
| Quote | بيتحط كسطر يبدأ بـ `>` وبعده سطر فاضي. شكله مقتبس بس مش رد واتساب حقيقي. |
| Keyword replies | قاعدة في كل سطر، الشكل تحت. |
| Append keyword list | no أو yes. مع yes قائمة الكلمات بتظهر تحت رسالة الترحيب، كلمة في كل سطر، والرد الكامل بيتبعت لما العميل يكتب الكلمة. |
| Contact name / Contact phone / Incoming message | القيم اللي {name} و{phone} و{message} بتشاور عليها. |

## Two devices, and the node ignores its own messages / جهازين، والنود بتتجاهل رسايلها

**EN** — The webhook row and the reply can sit on different devices. The reply goes out from the device
chosen on this node, not from the device that received the message, and that device must be a member of
the group. The flow is two nodes: the Whats360 Webhook trigger and this node.

**EN** — The node ignores its own messages: a message that comes from the same device that sends the reply still reaches the flow, and the node skips it without replying.

**AR** — صف الويب هوك والرد ممكن يكونوا على جهازين مختلفين. الرد بيطلع من الجهاز المختار على النود دي، مش
من الجهاز اللي استقبل الرسالة، والجهاز ده لازم يكون عضو في الجروب. والفلو نودين: تريجر Whats360 Webhook
والنود دي.

**AR** — «النود بتتجاهل رسايلها»: أي رسالة جاية من نفس الجهاز اللي بيرد بتوصل للفلو، والنود بتسكبها من غير رد.

**Evidence / الدليل**: 2026-12-12, a live group run: the webhook row on one device, the replies from a
second device, five replies delivered in the group, and six runs after the five replies each arrived from the replying device and were skipped by the node with "inbound came from this node own sending device".
تجربة حقيقية في جروب: الهوك على جهاز، والردود من جهاز تاني، وخمس ردود وصلت، وست تشغيلات بعد الخمس ردود وصلت من جهاز الرد وسكبتها النود بالرسالة "inbound came from this node own sending device".

## شكل سطر القاعدة

`كلمة أو أكتر مفصولة بفاصلة | الوضع | نص الرد | النوع | رابط الملف`

الأجزاء 1 و2 و3 أساسية، والرابع والخامس اختياريين. الفاصلة في الجزء الأول معناها أكتر من كلمة لنفس
الرد، ولازم تكون الفاصلة الإنجليزية (`,`)، لأن الفاصلة العربية (`،`) مش بتفصل الكلمات. الأوضاع: جزء (الافتراضي لو الجزء التاني فاضي)، كلمة، يساوي، ولكل وضع أسماء عربية وإنجليزية.
الجزء الرابع بيحدد نوع الرد للقاعدة دي وبيتغلب على النود: نص أو صورة أو ملف أو صوت أو فيديو، وكذلك
pdf وimg وvoice وmp4.

## المطابقة

الكلمة والرسالة الواردة بيتطبعوا الأول: التشكيل والتطويل بيتشالوا، و أ إ آ ٱ بتتوحد لـ ا، وى لـ ي، وة
لـ ه، واللاتيني بيصغر، والمسافات بتتوحد، والـ"ال" من أول كل كلمة بتتشال.

وضع "جزء" الافتراضي بيطابق لو الرسالة تحتوي الكلمة، أو الكلمة تحتوي كلمة من الرسالة طولها 3 حروف أو
أكتر، مع تجاهل كلمات الوقف من في على عن الى ان او لا ما هو هي يا. وكلمة ناقصة جوه الكلمة المفتاحية
بتطابق برضه: القاعدة السلام عليكم بترد على سلا. فاختار كلماتك المفتاحية القصيرة بعناية.

## أنواع الرد

نوع الرد بيتحدد لكل قاعدة في الجزء الرابع. ولما النوع يبقى ملف، النوع بيتقرأ من امتداد الرابط:
jpg وjpeg وpng وwebp صورة، pdf مستند، mp3 صوت، mp4 وmov وwebm وm4v فيديو. ولو الامتداد مش معروف
ومفيش جزء رابع، النود بترمي خطأ بيذكر الرابط بدل ما تخمّن، ومفيش حاجة بتتبعت.

## حدود الوسائط

رابط مباشر بس. filetourl.org ينفع لتجربة سريعة، بس الخطة المجانية 3 رفعات في اليوم والرابط بيموت بعد
30 يوم، فلو المحل عنده استضافة خاصة يستخدمها. والملف اللي بيتقدم application/octet-stream بيوصل
فيديو صح لأن Whats360 بيقرأ المحتوى، والمستندات هي الحالة الهشة.

## فلوان بتريجر واحد لكل واحد

الردود على الرسائل محتاجة فلو بتريجر Whats360 Webhook. والإرسال الدوري محتاجة فلو تاني بتريجر
Schedule. الفلو الواحد بيشيل تريجر واحد.

## الحفظ مش نشر

الحفظ بيكتب مسودة. اضغط Publish بعد الحفظ، وزرار Publish بيظهر بعد ما الفلو يرجع شغال. من غيره الفلو
بيفضل يشتغل بالنسخة القديمة.

## التوقيت

أول رد بعد ما الفلو يشتغل ممكن ياخد لحد حوالي 30 ثانية، والردود اللي بعده أسرع.

## Proven success path / طريقة النجاح المثبتة

**Exact setup**
1. Trigger: Whats360 Webhook on the device that is inside the group.
2. Chat jid: map `body.message.chat_jid` (the group's `...@g.us`) into the node's jid field.
3. Device: the device that sends the reply. It can be the device that received the message, or another device that is a member of the group.
4. A keyword rule with its reply, and the mention number when the reply has to name someone.

**Values that worked**
- jid = `{{body.message.chat_jid}}` (a group jid)
- device = the reply device, a member of the group; it can differ from the device on the webhook row
- mention = the number to name, taken from the event, not typed

**Fields that break it**
- A typed number in the jid field, or a `...@s.whatsapp.net` jid for a group: `invalid jid`.
- `sender_jid` used as the mention or the recipient: it is a LID, not a phone number.
- A device that is not in the group: the send fails.
- A rule line without a mode keyword when the mode is not the default: the line is read as text.

**Evidence**: confirmed on the group node in the 2026-12-12 test: the webhook row sat on one device, the replies went out from a second device, and five replies were delivered in the group.

**الإعداد الصح**: التريجر Whats360 Webhook على الجهاز اللي جوه الجروب، وخانة jid بتاخد `body.message.chat_jid` بتاع الجروب، والجهاز اللي بيبعت الرد (ممكن يكون غير الجهاز اللي استقبل، بشرط يكون عضو في الجروب)، وقاعدة كلمة مفتاحية مع الرد والمنشن لو الرد بينادي حد.

**القيم اللي اشتغلت**: jid = `{{body.message.chat_jid}}` (جروب)، والجهاز هو جهاز الرد وعضو في الجروب، والمنشن من الحدث مش مكتوب بإيد.

**حقول بتكسر النود**: رقم بإيد في خانة jid أو jid من نوع `...@s.whatsapp.net` لجروب (`invalid jid`)؛ `sender_jid` كمنشن أو كمستقبل (ده LID)؛ جهاز مش موجود في الجروب (الإرسال بيفشل).

**الدليل**: مؤكد على نود الجروب في تجربة 2026-12-12: صف الهوك على جهاز، والردود طلعت من جهاز تاني، وخمس ردود وصلت في الجروب.

## اللي النود مابتعملهوش

مفيش قايمة جروبات ولا إدارة جروبات. مفيش رد واتساب حقيقي على رسالة معينة؛ الاقتباس نص فقط. مفيش منشن
من الـLID. مفيش كابشن أصلي للصوت. مفيش تاريخ الجروب ولا قراءة رسايله.
