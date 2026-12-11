# The chat-bot node of the شحن flow

The node that answers WhatsApp replies by keyword, with a catch-all path that sends nothing when no
keyword matches. It is built from the plug's **Match Numbered Reply** action plus one IF branch and a
Break, and it lives in the shipping flow:

- Flow: `scriS9g9Ciqv` — "Send text message", version 6.1.0, **Paused** (stopped on request on
  2026-12-11)
- Builder: https://flow.viasocket.com/projects/20642/proj20642/workflow/scriS9g9Ciqv/draft
- Action used: Match Numbered Reply (`match_numbered_reply`, row `row41he6p0oy`, version
  `rowjq7tt0hpx`)
- Arabic version of this page: [chat-bot-shipping-ar.md](chat-bot-shipping-ar.md)

The JavaScript chat-bot variant that replies on its own from inside the code is a different node and is
documented in [chat-bot-and-order-collector.md](chat-bot-and-order-collector.md).

---

## 1) What the node does

1. Takes the text of the incoming message.
2. Compares it with a keyword map: one option per line, label first, then `|`, then the keywords.
3. Returns the option it matched, or `matched: false` with the catch-all label.
4. The flow branches on `matched`: a matched reply goes on to the send step; an unmatched one hits a
   Break and the run ends without sending anything.

The action stores nothing. It matches against the map you give it, not against a question an earlier
step asked, so one flow handles one open question at a time.

---

## 2) Where it sits in the flow

| # | Step | Type | What it does |
|---|------|------|--------------|
| 1 | New Incoming Message | Trigger (Whats360) | Receives the WhatsApp message |
| 2 | Match Numbered Reply | Action | Keyword match, returns `matched`, `option_label`, `option_index` |
| 3 | IF | IF group | `context.res.Match_Numbered_Reply.matched === false` |
| 3a | Break | Break (`terminate`) | On the unmatched path: ends the run, sends nothing |
| 4 | Send Text Message | Action | Runs only when the run was not terminated: sends the reply |

---

## 3) Inputs of the Match Numbered Reply node

| Input | What it controls | Current value in this flow |
|-------|------------------|----------------------------|
| `message_text` | The text to match | `body.message.content` from the trigger |
| `match_mode` | How a keyword must appear (section 4) | `contains` (تحتوي على الكلمة) |
| `keyword_map` | One option per line: `label | keyword, keyword` | `1) شحن \| شحن` and `2) الشحنة \| الشحنة, الطلب` |
| `catch_all` | The label returned when nothing matches | `أخرى` |

`keyword_map` as it is stored in the flow:

```
1) شحن | شحن
2) الشحنة | الشحنة, الطلب
```

- The label is everything before the `|` and is returned as written, number included.
- The keywords are everything after the `|`, separated by commas.
- Line order is match order: the first line with a matching keyword wins.
- The number in front is for reading only; it is not a keyword.

---

## 4) The three matching modes

| Mode | Value | Matches when | Example: keyword `شحن` and message `عايز الشحنة` |
|------|-------|--------------|--------------------------------------------------|
| تحتوي على الكلمة | `contains` (default) | The keyword appears anywhere in the message | matches |
| كلمة كاملة | `word` | The keyword appears as a whole word | does not match |
| الرسالة كلها | `message` | The whole message equals the keyword | does not match |

Before comparing, both sides are normalised: case is ignored, Arabic diacritics and tatweel are
removed, `أ إ آ ٱ` become `ا`, `ى` becomes `ي`, `ة` becomes `ه`, and repeated spaces collapse. So
`الشحنه` matches the keyword `الشحنة`.

An empty message matches nothing and comes back with the catch-all label.

---

## 5) Outputs

| Field | Meaning |
|-------|---------|
| `text` | The message text as received |
| `matched` | `true` when a keyword matched, `false` otherwise |
| `option_label` | The matched line's label, or the catch-all label when nothing matched |
| `option_index` | 1-based line number of the match; `null` when nothing matched |
| `match_mode` | The mode that was used (`contains`, `word` or `message`) |
| `options_known` | The labels of every line in the map |

---

## 6) The catch-all guard

The IF branch tests `matched === false`, and the unmatched path contains a **Break** in `terminate`
mode. The send step sits after the IF group, so:

- matched → the false branch is not taken → the send step runs → one reply.
- unmatched → the Break ends the run → the send step never runs → no reply at all.

The catch-all label is still returned in `option_label`, so a later step can tell "unmatched" from a
real option if you want to answer it one day. Today the guard means it never causes a send.

---

## 7) Behaviour, case by case

| Incoming text | `matched` | `option_label` | `option_index` | What the flow does |
|---------------|-----------|----------------|----------------|--------------------|
| `شحن` | `true` | `1) شحن` | 1 | Sends the reply |
| `الشحنة` | `true` | `1) شحن` | 1 | Sends the reply — line 1 wins, because `شحن` is inside `الشحنة` |
| `عايز الطلب` | `true` | `2) الشحنة` | 2 | Sends the reply |
| `الشحنه` (ة written as ه) | `true` | `1) شحن` | 1 | Sends the reply |
| `مرحبا` | `false` | `أخرى` | `null` | Break ends the run, nothing is sent |
| An empty message | `false` | `أخرى` | `null` | Break ends the run, nothing is sent |
| An image or voice note with no text | `false` | `أخرى` | `null` | Break ends the run, nothing is sent |

Note the second row: with `contains` and this map, `الشحنة` is caught by line 1 before line 2 is
reached. When two keywords overlap, put the longer, more specific one on the earlier line.

---

## 8) Worked examples

**A. A matched keyword**

Incoming `شحن` → `matched: true`, `option_label: "1) شحن"`, `option_index: 1`,
`options_known: ["1) شحن", "2) الشحنة"]` → the IF is false → Send Text Message runs.

**B. A message outside the flow**

Incoming `مرحبا` → `matched: false`, `option_label: "أخرى"`, `option_index: null` → the IF is true →
Break (`terminate`) → the run ends and no message is sent. This is the case the guard exists for: a
stranger's message must not get a shipping reply.

**C. Changing the reply**

The reply text is not part of the matching node. It is the **Send Text Message** step after the IF:
recipient `body.message.chat_jid`, device `body.instance_id`, and the message body, which in this
flow still carries the demo value `{name}` (the contact-name placeholder). Put the real shipping reply
there, for example «أهلا، الشحن بيتم خلال ٣ أيام. ابعتلنا عنوانك.».

---

## 9) Notes

- The flow is **Paused** since 2026-12-11; the configuration above is the saved state of that flow.
- The guard depends on the send step sitting after the IF group. If you move the send inside the
  matched path, keep the Break on the other path.
- `keyword_map` and `catch_all` are plain text inputs, so they can be mapped to variables from an
  earlier step if the keywords should come from a sheet or another app.
