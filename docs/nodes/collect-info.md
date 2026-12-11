# The collect-info node («جمع المعلومات»)

A JS Code node that runs one guided Arabic conversation over WhatsApp and hands the finished
order to a fixed number. One run per incoming message; the conversation itself lives in ViaSocket
Memory, so each message picks up where the last one stopped.

- Flow: `scriDqSOG4ys` — "Arabic contact info collection via chat", Live
- Builder: https://flow.viasocket.com/projects/20642/proj20642/workflow/scriDqSOG4ys/draft
- Node type: JS Code · Function Name `collect info`
- Arabic version of this page: [collect-info-ar.md](collect-info-ar.md)

The webhook address of the flow is kept in ViaSocket only and is never written into this repository.

---

## 1) What the node does

1. Reads the sender's chat id, the message text and the message id from the trigger body.
2. Reads the sender's stored conversation from Memory.
3. Decides one of: start, ask the next question, reject a wrong answer and repeat the question,
   finish the order, or do nothing.
4. Sends its replies through the Whats360 API with the same device that received the message.
5. Returns the new conversation state so the flow can write it back to Memory.

It never asks a question twice for the same message, and it never answers a message that is not the
start keyword when no conversation is active.

---

## 2) Where it sits in the flow

| # | Step | Type | What it does |
|---|------|------|--------------|
| 1 | New Incoming Message | Trigger (Whats360) | Receives the WhatsApp message |
| 2 | extract chat jid | JS Code | Pulls `chat_jid` out of the message; it is the Memory key |
| 3 | Find record | Memory (built-in) | Reads the sender's records: filter `ci_chat_jid` = `extract_chat_jid.chat_jid` |
| 4 | **collect info** | JS Code | The conversation: start, questions, type checks, error messages, the order |
| 5 | IF | IF / MultiPath | Two empty paths; the real stop is inside the node (`skipped`) |
| 6 | Create a record | Memory (built-in) | Writes the new state back: `ci_chat_jid`, `ci_state`, `ci_updated`, `ci_last_mid` |

The node must be given its data through Input Values. A JS Code step in ViaSocket receives nothing
until each value it needs is declared and mapped, so an unmapped `body` makes the node run with an
empty `chat_jid` and return `handled: false`.

---

## 3) Input Values

Everything below is editable in the node panel. No Arabic text is hard-coded in the code.

| Input | What it controls | Current value |
|-------|------------------|---------------|
| `body` | The trigger body (message, sender, id, timestamp) | mapped to `body` |
| `memory` | The output of the **Find record** step | mapped to `Find_record` |
| `start_keyword` | The word that opens a conversation | `ابدأ` |
| `questions` | The ordered questions as JSON (section 4) | the three-question array |
| `dest_number` | Where the finished order is sent; international format, no `+`, no spaces | `201234567890` |
| `done_text` | The thank-you message sent after the last answer | `تم استلام طلبك، شكرا!` |

Two more values exist in the code as defaults and only work if you add them as Input Values:
`cancel_words` (default `الغاء`) and the API base. Leave the API base alone.

Changing `dest_number` is the only edit needed to route orders somewhere else. Empty `dest_number`
keeps the order in the node's output instead of sending it, and the run reports
`skipped: "dest_number empty, order not sent"`.

---

## 4) The questions JSON

`questions` is a JSON array. The order of the array is the order of the conversation.

| Field | Meaning |
|-------|---------|
| `key` | The answer's field name; it appears in the output and in the order text |
| `label` | The Arabic label used in the finished order (`الاسم: ...`) |
| `text` | The question sent to the person |
| `type` | `text`, `number` or `phone` |
| `error` | The Arabic message sent when the answer is not of that type; the same question follows it |

Current value:

```json
[
  {
    "key": "name",
    "label": "الاسم",
    "text": "اكتب اسمك من فضلك.",
    "type": "text",
    "error": "الاسم لازم يكون حروف، اكتبه تاني."
  },
  {
    "key": "age",
    "label": "السن",
    "text": "كام سنك؟",
    "type": "number",
    "error": "السن لازم يكون رقم، اكتبه تاني."
  },
  {
    "key": "address",
    "label": "العنوان",
    "text": "ايه عنوانك بالتفصيل؟",
    "type": "text",
    "error": "العنوان لازم يكون حروف، اكتبه تاني."
  }
]
```

Validation runs on the trimmed answer:

| `type` | Accepted | Rejected |
|--------|----------|----------|
| `text` | Any non-empty text | An empty message |
| `number` | Digits, including Arabic-Indic digits (`٤٠` is accepted as 40) | Letters and words such as `عشرة` or `abc` |
| `phone` | A phone-shaped value | Text without digits |

Add or remove questions freely: the node walks the array in order and finishes after the last entry.
The finished order is built from `label` and the answer, one line per question:

```
طلب جديد
الاسم: نور
السن: 40
العنوان: شارع الجيش، المنصورة
```

---

## 5) Memory

Four keys, one record per message:

| Key | Written from | Meaning |
|-----|--------------|---------|
| `ci_chat_jid` | `collect_info.chat_jid` | The sender's chat id; the lookup key |
| `ci_state` | `collect_info.memory_state` | The conversation as JSON text (below) |
| `ci_updated` | `body.timestamp` | When the record was written; the newest record wins on read |
| `ci_last_mid` | `body.message.id` | The id of the last message this node processed |

`ci_state` holds:

```json
{"active": true, "i": 1, "answers": {"name": "نور"}, "last_mid": "TS9102"}
```

- `active` — a conversation is open.
- `i` — index of the question being asked now.
- `answers` — the answers collected so far, keyed by `key`.
- `last_mid` — the same message id as `ci_last_mid`, kept inside the state as a second copy.

The node writes a new record instead of editing the old one, so the flow reads back the record with
the newest `ci_updated`. On the last answer the state is reset to
`{"active": false, "i": 0, "answers": {}, "last_mid": "<the last message id>"}`.

---

## 6) Outputs

| Field | Meaning |
|-------|---------|
| `ok` | The node ran |
| `handled` | This message belonged to the node's work |
| `started` | The start keyword opened a conversation |
| `in_progress` | An answer was accepted and a question follows |
| `order_complete` | The last answer arrived |
| `invalid` | The answer failed the type check |
| `cancelled` | A cancel word ended the conversation |
| `duplicate` | The message id was already processed |
| `skipped` | Why the node sent nothing; empty when it worked |
| `chat_jid`, `incoming_id`, `last_mid`, `sender_name`, `instance_id` | Message identity |
| `answer` | The answer text that was accepted or rejected |
| `question`, `question_key`, `question_index` | The question being asked now |
| `error_text` | The error message that was sent |
| `order_text` | The finished order |
| `order_sent`, `order_id`, `dest_used` | Whether the order left, its message id, and the number used |
| `sent[]`, `reply_ids[]` | Every send with `to` (`sender` or `destination`), text, `ok` and message id |
| `memory_object_id` | The Memory record the state was read from |
| `memory_state` | The state to write back |
| `need_write` | Whether a write is worth doing |
| `msg_ts` | The trigger timestamp used for `ci_updated` |

---

## 7) Behaviour, case by case

| Case | What the node does | What you see in the output |
|------|--------------------|----------------------------|
| Start keyword (`ابدأ`), no open conversation | Sends the first question | `started: true`, `question_index: 0`, one send |
| Any other message, no open conversation | Sends nothing, keeps the state | `handled: false`, `skipped: "no active conversation and not the start keyword"`, `sent: []` |
| A valid answer with questions left | Stores the answer, sends the next question | `in_progress: true`, `question_index` of the next question |
| An answer of the wrong type | Sends that question's `error`, then the same question again, does not advance | `invalid: true`, two sends, `question_index` unchanged |
| The last answer | Sends `done_text` to the sender, then the order to `dest_number`, resets the state | `order_complete: true`, `order_sent: true`, `order_id` |
| The last answer with an empty `dest_number` | Sends `done_text`, keeps the order in `order_text` | `order_sent: false`, `skipped: "dest_number empty, order not sent"` |
| The same message id again | Sends nothing | `duplicate: true`, `need_write: false`, `sent: []` |
| A cancel word while a conversation is open | Sends «تم إلغاء الطلب.» and clears the state | `cancelled: true` |
| Memory empty or unreadable | Treats the sender as new; the start keyword still works | `memory_object_id: ""` |

---

## 8) Worked examples

**A. A complete conversation (test run on this flow, 11:34 UTC)**

| Message | id | Node result |
|---------|----|-------------|
| `ابدأ` | TS9101 | `started: true`, sends «اكتب اسمك من فضلك.» → `3EB0892E17586484348248` |
| `نور` | TS9102 | `question_index: 1`, sends «كام سنك؟» → `3EB0D6B0D74F807DD880A3` |
| `abc` | TS9103 | `invalid: true`, sends «السن لازم يكون رقم، اكتبه تاني.» → `3EB012C79A82ADC03DE6E7`, then «كام سنك؟» → `3EB04E54EC221804D14CBC`, still `question_index: 1` |
| `40` | TS9104 | `question_index: 2`, sends «ايه عنوانك بالتفصيل؟» → `3EB030D85BEC7F4C708D59` |
| `شارع الجيش، المنصورة` | TS9105 | `order_complete: true`, sends «تم استلام طلبك، شكرا!» → `3EB0D2F242AC0B5CFCC111`, then the order to `201234567890` → `3EB058E06AFFC8EDFF8D1F` |

Order text of that run: `طلب جديد / الاسم: نور / السن: 40 / العنوان: شارع الجيش، المنصورة`.

**B. A real WhatsApp conversation (same flow, 11:37 UTC)**

`ابدأ` → `محمد` → `عشرة` (rejected as a number, error id `3EB0BDB1A20328F794E9A5`, question repeated
with id `3EB045AF8C65FDB0901397`) → `٤٠` (accepted as 40; Arabic-Indic digits are converted) →
`مصر` → done with id `3EB00D5D12771703A45A50`, order id `3EB04A09F44D9EA5E81FDE`, order text
`طلب جديد / الاسم: محمد / السن: ٤٠ / العنوان: مصر`.

**C. A message outside the flow**

A message that is not the start keyword while no conversation is open returns
`handled: false`, `skipped: "no active conversation and not the start keyword"` and `sent: []`.
Nothing is sent and the stored state is unchanged. The same message id sent twice returns
`duplicate: true` with `sent: []`; the duplicate guard was proven on the earlier build of this node
(flow `scri9E80j7gy`, Version 6, 13:29 EET): first run answered with id `3EB07DDC5C1B0B69FEFE55`,
the repeat returned `duplicate: true` and no send.

---

## 9) Limits and notes

- The duplicate guard is per message id and covers retries that arrive one after the other. Two
  retries of the same message that arrive within the same second can both read Memory before either
  write lands, and both can answer.
- The Whats360 webhook for this flow also receives the account's own outgoing messages when both
  events are selected on the webhook. The node keys off the message text and the stored state, not
  the event type, so its own replies arrive as runs; in the observed runs they were skipped with
  `skipped: "no active conversation and not the start keyword"`. Treat that as observed behaviour,
  not a guarantee: select only the incoming event on the webhook.
- The node sends through the Whats360 API from inside the code, with the device taken from the
  message (`instance_id`). The token lives in the node, never in this repository.
- The IF step after the node has two empty paths; the stop is done inside the node. A condition on
  `collect_info.skipped != ""` cannot separate the cases, because an empty string is dropped from
  the step output.
