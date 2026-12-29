# Numbered Option Reply

<!-- hand-added page: the item is published in the app but has no generated page in the manifest export. Keep it when the manifest is regenerated. -->

- key: `numbered_option_reply`
- type: trigger (fires on every incoming WhatsApp message)
- version: V9 published (trigger `<ROW_ID>`, live version record `<ROW_ID>`, read 2026-12-12)

## What it does

Fires on an incoming WhatsApp message and matches the text against a keyword map, so a reply to a
numbered question comes out labelled. Example: the customer answers `1` to a question sent by
[Send Numbered Options](../actions/send_numbered_options.md), and this trigger hands the flow the
matched label and its index. It matches first match in list order, numbers match implicitly in Latin
and Arabic-Indic digits, and a reply that matches nothing comes out with the catch-all label instead
of being dropped.

بيشتغل على رسالة واتساب واردة ويطابق نصها على خريطة كلمات، فردّ السؤال المرقم بيطلع بلابل جاهز.
المطابقة أول تطابق بترتيب القايمة، والأرقام بتطابق ضمنيًا بالعربي والإنجليزي، وأي رد ما بيطابقش
بيطلع بلابل الـcatch-all بدل ما يترمي.

## Inputs / المدخلات

| field | label | required | what it is | example |
|---|---|---|---|---|
| `keyword_map` | Keyword map (one per line) | required | One line per option, as label followed by its keywords. Longer, more specific keywords go first. | line 1 `1) Shipping \| shipping, ship`, line 2 `2) Shipment \| shipment, order` |
| `match_mode` | Matching mode | required | `contains` (default), whole word, or the whole message. | `contains` |
| `catch_all` | Catch-all label | optional | The label used when no keyword matches. | `Other` |

## Proven success path / طريقة النجاح المثبتة

This section is about matching, not sending: the trigger never sends anything.

**Exact setup**
1. Keyword map on the trigger itself, one line per option: the label, then a pipe, then the keywords.
   Example: `1) Shipping | shipping, ship`.
2. Matching mode: contains (the default), whole word, or the whole message.
3. Catch-all label: the label used when nothing matches.
4. No device and no recipient on this node: the flow's send action does the sending.

**Values that worked**
- Map lines with the longer, more specific keyword above the shorter one.
- Mode `contains` for free text; whole word when a short keyword keeps stealing a longer one.
- A catch-all label that the flow can branch on.

**Fields that break it**
- A line without the pipe: the whole line is read as a label with no keywords, so it never matches.
- A shorter keyword above a longer one in `contains` mode: the shorter wins by list order.
- Numbers written only in one script in the map: the leading number of each line matches in Latin and
  Arabic-Indic digits anyway, so write the map for words, not for digits.
- Expecting storage: the trigger keeps nothing, so it matches the map on the trigger, not a question
  sent in an earlier run.

**Behaviour worth knowing**
- The trigger fires even when nothing matches: the event carries `matched` false and the catch-all
  label, so no reply is dropped silently.
- One open question per flow. Several open questions at once need external storage.

**Evidence**: the matching code was run against a set of replies (Latin and Arabic-Indic digits,
keywords, and text that matches nothing) and each answer landed on the expected option, in the
2026-12-12 tests. The docs state it as measured, not inspected.

**الإعداد الصح**: خريطة الكلمات على التريجر نفسه، سطر لكل خيار: اللابل ثم علامة | ثم الكلمات (مثلاً `1) Shipping | shipping, ship`). ووضع المطابقة: تحتوي على الكلمة (الافتراضي)، كلمة كاملة، أو الرسالة كلها. ولبل الـcatch-all للحالة اللي مفيش فيها تطابق. مفيش جهاز ولا مستقبل على التريجر: الإرسال شغل أكشن الإرسال في الفلو.

**القيم اللي اشتغلت**: الكلمة الأطول والأخص فوق الأقصر، ووضع contains للنص الحر، وكلمة كاملة لما كلمة قصيرة تسرق الأطول، ولبل catch-all الفلو يقدر يفرّع عليه.

**حقول بتكسرها**: سطر من غير | (بيتقرا لابل من غير كلمات فمش بيطابق)؛ كلمة أقصر فوق أطول في وضع contains (الأقصر بيكسب بترتيب السطور)؛ توقّع تخزين (التريجر مابيخزّنش، فبيطابق على خريطته هو مش على سؤال اتبعت في تشغيل قديم).

**سلوك مهم**: التريجر بيقوم حتى لو مفيش تطابق، والحدث بيحمل matched=false ولبل الـcatch-all، فمفيش رد بيتسقط بصمت. وسؤال واحد مفتوح لكل فلو؛ أكتر من سؤال مفتوح محتاج تخزين خارجي.

**الدليل**: كود المطابقة اتشغّل على مجموعة ردود (أرقام عربي وإنجليزي، وكلمات، ونص ما بيطابقش) وكل رد وقع على الخيار المتوقع، في تجارب 2026-12-12. ومكتوب في التوثيق كحاجة مقاسة مش بالنظر.

## Returns / المخرجات

The matched option label, its index, whether it matched, and the raw reply text. A reply that matches
nothing returns matched false with the catch-all label.

## Errors / الأخطاء

| what happens | what to do |
|---|---|
| Nothing fires. | The webhook is off or the URL changed: in Whats360 open Webhooks, check the event, the URL and the Activate switch. |
| A reply matches the wrong option. | In `contains` mode a shorter keyword that is the start of a longer one wins by list order. Put the longer keyword above the shorter one, or switch to whole word. |
| A reply matches nothing. | Expected when the text is outside the map: it comes out with the catch-all label, not silently dropped. Add the word to the map if it should match. |

## Worked example / مثال

The map is `1) Shipping | shipping, ship` then `2) Shipment | shipment, order`, mode `contains`. The
customer answers `أريد الشحنة`. Whole word matching puts it on option 2, while the default contains
mode puts it on option 1, because شحنة contains شحن. That is the map-authoring caveat, and it is why
the longer keyword goes first.

الخريطة: `1) Shipping | shipping, ship` وبعدها `2) Shipment | shipment, order`، والوضع `contains`.
العميل بيرد `أريد الشحنة`. المطابقة بكلمة كاملة بتحطها على الخيار 2، لكن وضع contains الافتراضي
بيحطها على الخيار 1 لأن شحنة فيها شحن. وده سبب إن الكلمة الأطول بتتكتب الأول.

## Limits and traps / الحدود والمصايد

- **One open question at a time.** The pair stores nothing, so the map in this trigger is the only
  state. Several open questions at once need external storage.
- **A trigger cannot send.** It hands values to the flow; a send action does the sending.
- **The body is signed.** Whats360 sends X-Webhook-Signature: sha256=<hex>, an HMAC-SHA256 of the raw request body keyed by the webhook Secret, so verify the signature before treating the payload as genuine.

## Where it fits / مكانها في الفلو

The answering half of the pair with [Send Numbered Options](../actions/send_numbered_options.md). The
chat-bot node page shows the same matching used with a catch-all guard:
[chat-bot-shipping.md](../nodes/chat-bot-shipping.md).
