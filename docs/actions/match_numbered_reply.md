# Match Numbered Reply

<!-- hand-added page: the item is published in the app but has no generated page in the manifest export. Keep it when the manifest is regenerated. -->

- key: `match_numbered_reply`
- type: action (matching, sends nothing)
- version: V1 published

## What it does

Takes the text of an incoming message and a keyword map, and returns which option it matched, so a
flow can branch without a second trigger. Example: the message text comes from
[Whats360 Webhook](../triggers/new_incoming_message.md) and this action returns the label and the
index the flow branches on. It sends nothing and stores nothing; it is pure matching, and its code was
run against a set of replies rather than inspected.

بياخد نص رسالة واردة وخريطة كلمات، ويرجّع الخيار اللي اطابق علشان الفلو يفرّع من غير تريجر تاني.
ما بيبعتش وما بيخزّنش، هو مطابقة بس.

## Fields / الحقول

| field | label | required | what it is | example |
|---|---|---|---|---|
| `message_text` | Incoming message text | required | The text to match, usually mapped from Whats360 Webhook. | `body.message.content` |
| `keyword_map` | Keyword map (one per line) | required | One line per option, as label followed by its keywords. Longer keywords first. | line 1 `1) Shipping \| shipping, ship` |
| `match_mode` | Matching mode | required | `contains` (default), whole word, or the whole message. | `contains` |
| `catch_all` | Catch-all label | optional | The label used when nothing matches. | `Other` |

## Returns / المخرجات

The matched label, its index, and whether it matched. Unmatched text returns matched false with the
catch-all label, so the flow can answer it instead of dropping it.

## Errors / الأخطاء

| what happens | what to do |
|---|---|
| Empty map. | Nothing matches, by design. Fill the map before relying on the branch. |
| Wrong option matched. | Put the longer keyword above the shorter one, or switch mode to whole word. |
| Text arrives empty. | Map the Whats360 Webhook's `message` field, not the whole body, into the message text field. |

## Worked example / مثال

Map `1) Shipping | shipping, ship`, mode `contains`, text `1`. It matches option 1 with index 1, and
the leading number is stripped from the label. The same code matched `١` in whole-message mode and
returned matched false with the catch-all label for an unmatched reply.

## Limits and traps / الحدود والمصايد

- **First match in list order wins**, and in contains mode a shorter prefix beats a longer keyword
  that comes after it.
- **It is not a trigger.** It needs text from somewhere; it cannot start a flow.
- **No storage.** One open question at a time, same as the pair it belongs to.

## Where it fits / مكانها في الفلو

The third member of the numbered options set: Send Numbered Options asks, this action matches inside
one flow, and Numbered Option Reply does the same job as a trigger. The worked build is in
[chat-bot-shipping.md](../nodes/chat-bot-shipping.md).
