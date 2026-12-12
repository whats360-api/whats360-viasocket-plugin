# Send Numbered Options

<!-- hand-added page: the item is published in the app but has no generated page in the manifest export. Keep it when the manifest is regenerated. -->

- key: `send_numbered_options`
- type: action (CREATE / Send)
- version: V6 published (action `rowjft0iu8w0`, live version record `rowc4fhg714m`, read 2026-12-12)

## What it does

Sends one WhatsApp message that carries a numbered list of choices, so the customer can answer with a
number. Example: ask "Choose the service you need" with two lines, and the customer answers "1". The
API has no button, interactive or poll message type, so a numbered list in the body is the only shape
that exists; this action writes it for you and numbers the lines in list order. It sends to one
recipient, like the other send actions, and it stores nothing: the reply side matches against its own
keyword map.

بيبعت رسالة واتساب واحدة فيها قايمة خيارات مرقمة، فالعميل يرد برقم. الـAPI ما فيهاش أزرار ولا رسايل
تفاعلية، فالقايمة المرقمة في نص الرسالة هي الشكل الوحيد الموجود، والأكشن دي بتكتبها وترقم السطور
بترتيبها. بتبعت لمستقبل واحد زي باقي أكشنات الإرسال، وما بتخزّنش أي حاجة.

## Fields / الحقول

| field | label | required | what it is | example |
|---|---|---|---|---|
| `instance_id` | Device | required | The Whats360 device that sends. One device per node. | your own device |
| `jid` | Recipient | required | A phone number with country code, or a full JID. One recipient. | `201030741766@s.whatsapp.net` |
| `question` | Question | required | The text shown above the list. Nothing is hardcoded in either language. | `Choose the service you need` |
| `options` | Options (one per line) | required | The labels the customer sees, one per line. The action numbers them in this order. | line 1 `Shipping`, line 2 `Shipment` |
| `min_delay_seconds` | Minimum delay (seconds) | optional | The shortest random wait before sending, 0 to 10. | `0` |
| `max_delay_seconds` | Maximum delay (seconds) | optional | The longest random wait before sending, up to 10. | `5` |

## Proven success path / طريقة النجاح المثبتة

**Exact setup**
1. Device: the Whats360 device that sends, chosen from the connection.
2. Recipient: one number with its country code, or a full jid. One recipient per node.
3. Question: the text above the list, in the customer's language.
4. Options: **one option per line.** The action numbers them in this order.
5. Delays: leave 0 to 10, or leave them alone.

**Values that worked**
- Options typed as separate lines, for example `Shipping` on one line and `Shipment` on the next: the customer sees a numbered list, 1 and 2.
- Question text of your own, any language.

**Fields that break it**
- **Commas between options**: the whole thing becomes one numbered option, `1) Shipping, Shipment`, with the labels glued together. This is the trap that was measured today.
- A recipient without a country code, or a name instead of a number: `invalid jid`.
- A maximum delay above 10: the field is capped and the node rejects the value.
- A device from another connection: `instance not found`.

**Evidence**: 2026-12-12 test. Options written with commas came out as a single numbered option with the text glued; the same options written one per line came out as a numbered list. The reply side then matches the number the customer sends.

**الإعداد الصح**: الجهاز اللي بيبعت، ومستقبل واحد برقمه الدولي أو jid كامل، وسؤال بلغة العميل، والخيارات **سطر لكل خيار**، والتأخير بين 0 و10.

**القيم اللي اشتغلت**: خيار في كل سطر (مثلاً `Shipping` في سطر و`Shipment` في اللي بعده) فالعميل بيشوف قايمة مرقمة 1 و2، والسؤال بنصك وبأي لغة.

**حقول بتكسر النود**: **الفاصلة بين الخيارات**: بتطلع خيار واحد مرقّم والنص متلزق (`1) Shipping, Shipment`) — وده اللي اتقاس النهاردة؛ رقم من غير كود دولة أو اسم بدل رقم (`invalid jid`)؛ تأخير أقصى أكبر من 10 (النود بترفض القيمة)؛ جهاز من اتصال تاني (`instance not found`).

**الدليل**: تجربة 2026-12-12: الخيارات المكتوبة بفواصل طلعت خيار واحد مرقّم والنص متلزق، ونفس الخيارات مكتوبة سطر لكل خيار طلعت قايمة مرقمة، والطرف التاني بيطابق الرقم اللي العميل بيبعته.

## Returns / المخرجات

Not confirmed. No real send has been made from this action, so its response shape is unproven and is
listed as unproven in [publishing-record.md](../../publishing-record.md). The five send actions
return `message` and `success`; treat this one the same way only after a real send is run and its
response read.

## Errors / الأخطاء

The in-band rule (the action fails and the message carries the HTTP status plus the server's own text)
is documented for the five send actions. For this one it is unproven, for the same reason: no send
has been run. What is documented and applies here: `403` means only "limit reached (messages or
requests)", and the docs do not separate an expired subscription from an exhausted package.

## Worked example / مثال

Ask with two options, in this order: `Shipping`, `Shipment`. The customer sees a numbered list and
answers `1`. The reply side matches it to option 1, `Shipping`, because each line's number is an
implicit keyword in both Latin and Arabic-Indic digits, and the leading number is stripped from the
label. Verified by running the trigger's matching code against a set of replies, not by inspection.

تسأل بخيارين بالترتيب: `Shipping` و`Shipment`. العميل بيشوف قايمة مرقمة ويرد بـ`1`، والطرف التاني
بيطابقها على الخيار الأول `Shipping`، لأن رقم كل سطر كلمة مفتاحية ضمنية بالعربي والإنجليزي، والرقم
بيتشال من اللابل. ده اتأكد بتشغيل كود المطابقة على مجموعة ردود، مش بالنظر.

## Limits and traps / الحدود والمصايد

**No storage: one open question at a time.** The action stores nothing and the reply trigger matches
against its own keyword map, so one flow handles one open question. Holding several open questions at
once needs external storage; this plug does not write to a sheet and its field help says so.

**In contains mode a prefix wins by list order.** A shorter keyword that is the start of a longer one
matches first, because matching is first match in list order. Put the longer, more specific keyword
above the shorter one.

**Single recipient, no spacing, and bulk belongs to campaigns.** This is one message to one number,
it fires back to back with the next node, and a flow is aborted at 50 seconds. A list belongs in a
campaign.

**No buttons, ever.** The API has no interactive message type, so the numbered list is not a
workaround for something the API does better; it is the only shape there is.

## Where it fits / مكانها في الفلو

The asking half of a pair: this action asks, and [Numbered Option Reply](../triggers/numbered_option_reply.md)
matches the answer. [The node map](../reference/node-map.md) shows where the pair sits next to the
seven core nodes.

**In the Connection field, click the connection itself, the one showing the key or the email.** That opens the list of every connection on this plug; pick one and save, and it is stored on that node only. The chip next to it opens a rename box for the connection, not the choice of connection.

«لاختيار الاتصال: في خانة الاتصال، دوس على الاتصال نفسه، اللي مكتوب فيه المفتاح أو الإيميل. ده بيفتح قائمة كل الاتصالات المسجلة على البلاجن، تختار واحد وتحفظ، والاتصال بيتثبت على النود دي لوحدها. والشريحة اللي جنبه بتفتح إعادة تسمية الاتصال، مش اختياره.»
