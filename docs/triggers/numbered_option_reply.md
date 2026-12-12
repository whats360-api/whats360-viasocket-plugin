# Numbered Option Reply

<!-- hand-added page: the item is published in the app but has no generated page in the manifest export. Keep it when the manifest is regenerated. -->

- key: `numbered_option_reply`
- type: trigger (fires on every incoming WhatsApp message)
- version: V9 published (trigger `rowimgvzknr4`, live version record `rowe6h3q4hz0`, read 2026-12-12)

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
- **No signature on the body.** Whats360 sends no signature or secret header, so the payload is data,
  not proof of origin.

## Where it fits / مكانها في الفلو

The answering half of the pair with [Send Numbered Options](../actions/send_numbered_options.md). The
chat-bot node page shows the same matching used with a catch-all guard:
[chat-bot-shipping.md](../nodes/chat-bot-shipping.md).
