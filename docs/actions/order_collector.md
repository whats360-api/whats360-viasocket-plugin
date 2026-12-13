# Order Collector

Collects answers from one WhatsApp conversation step by step and sends every message itself through the
Whats360 API: the next question, the error message and the finished order. The flow needs no send node.

- Action key in the app: `Order_Collector` · published **V11** `row7zseii4qy` (2026-12-13)
- Action page: https://flow.viasocket.com/developer/20642/plugin/rowytqjdijwn/action/rowiopil8s6k?versionId=row7zseii4qy
- Arabic version of this page: [order_collector-ar.md](order_collector-ar.md)
- V11 changes the description only: the perform code is byte-identical to V10 (sha256
  `cffcddb0654976e8d145e8cf8ee23e74bcf8916840e4fbb4d341ad361e905fb2` on both).

## What it does

One run per incoming message. The node reads the chat JID and the message text, looks its state up in the
Memory step's value, and decides:

1. **Start keyword** — the collection begins again from question 1 on the same record, and the node sends the
   first question.
2. **Answer** — the answer is validated against the question's type and saved, then the node sends the next
   question. An answer that does not fit the type gets the invalid-answer message plus the same question again,
   and the index does not move.
3. **Last answer** — the node builds the order, sends the customer the completion message with every question and
   answer, then sends the same order details to the forward number and to the group if they are set.

The state lives in ViaSocket Memory, not in the node, so every message picks up where the last one stopped. A
repeated delivery of the same message is ignored (`last_mid` in the state), and the state is keyed by the chat, so
two customers never share a conversation.

## Fields

| Field | Key | Required | What it does | Example |
| --- | --- | --- | --- | --- |
| Device | `instance_id` | yes | The Whats360 device that sends. Every message in the conversation goes out from this device. | `device_mvwo1uth` |
| Whats360 API token | `api_key` | no | The token from https://whats360.live/user/developers. Leave it empty to use the token stored on the connection. | (kept in the connection) |
| Start keyword | `start_keyword` | yes | The word that starts the collection over. Any other text while no collection is open is ignored. | `طلب` |
| Completion message | `done_text` | no | The first line sent to the customer with the finished order. Defaults to `تم تسجيل طلبك`. | `تم تسجيل طلبك` |
| Invalid answer message | `invalid_text` | no | Sent when the answer does not fit the question type; the question follows it again. | `الإجابة مش مفهومة` |
| Skip word | `skip_word` | no | The word that skips an optional question. `skip` also works in English. | `تخطي` |
| Questions | `questions_map` | no | The question list as key → question → type. Types: `text`, `number`, `link`, `date`, `choice`. A choice lists its allowed replies after a colon. | see the worked example |
| Forward to WhatsApp number | `forward_number` | no | A number with the international code that receives every finished order. | `201234567890` |
| Forward to group (Group ID) | `forward_group` | no | A group id from https://whats360.live/user/groups, shown under the group name and ending in `@g.us`. | `120363000000000000@g.us` |
| Banned numbers | `banned_numbers` | no | Optional. Numbers that must never receive the order, comma-separated with the international code. A banned destination is dropped silently, with no error: a banned forward number is emptied and its line is skipped, banned entries are removed from the forward list before sending, and in direct mode the banned destination is removed from the destinations. The customer still gets the order confirmation, the group is not filtered (numbers only), and the only sign a destination was dropped is that it does not come back in `forward_jids`. | `201234567890` |
| Source data | `source_data` | yes | The trigger body. The node reads `message.chat_jid`, the text and the message id from it. | the Webhook trigger output |
| State (from Memory step) | `memory` | no | The Memory record the conversation state is read from and written back to. Empty on the first message of a chat. | the Get record output |

The node also accepts `questions` (the same list as JSON), `group_id` and `dest_number`, which are older names
kept so existing flows keep working. New flows use the fields above.

## Question list

```json
{
  "name":  { "q": "الاسم؟",   "type": "text" },
  "qty":   { "q": "الكمية؟",  "type": "number" },
  "link":  { "q": "اللينك؟",  "type": "link" },
  "size":  { "q": "المقاس؟",  "type": "choice: S, M, L" }
}
```

Each key becomes a line in the order summary. The order of the questions is the order of the keys.

## Proven success path

Run on the live flow `scrihOwq0Oz3` on 2026-12-13: start keyword, then three answers (text, number, link). The
customer received the completion message, the forward number received the order, and the group received it too
(group message id `3EB0369FE0CC6B0F692D25`, 2026-12-13T15:32:05Z, text `طلب جديد / الاسم؟: هدى / الكمية؟: 5 /
اللينك؟: https://example.com/k / --- / الشات: …`).

## Returns

| Output | Type | Meaning |
| --- | --- | --- |
| `handled` | boolean | true when the message belonged to the collection and the node dealt with it |
| `reply_jid` | string | the chat the conversation runs in |
| `reply_text` | string | what the node sent: the next question, the invalid-answer message or the finished order |
| `state_key` | string | the Memory key (the chat JID) |
| `state_json` | string | the state to write back to Memory |
| `order_complete` | boolean | true on the message that carried the last answer |
| `order.order_id` | string | the incoming message id of the last answer, used as the order id |
| `order.answers` | object | every question key with the accepted answer |
| `summary_text` | string | the order summary, one line per question |
| `forward_text` | string | the summary plus the chat JID and the time, the body the number and the group receive |
| `forward_jids` | array | the destinations the order was forwarded to |
| `deliveries` | array | one entry per send: `jid`, `text`, and the Whats360 message id |

## Errors

| What happens | What the node reports |
| --- | --- |
| No API token in the field or on the connection | `Set the Whats360 API token from https://whats360.live/user/developers in the node settings.` |
| No device chosen | `No device selected.` |
| The device is not connected, or WhatsApp rejects the send | `Whats360 send to <jid> failed: <Whats360 error>`, including HTTP 463 from the API |
| The stored index is outside the question list | `Stored index is out of range for the current questions.` |
| The question list changed while a collection was open | the run returns `errors: ["question schema changed while a collection was open"]` and sends nothing |

## Limits and traps

- **One conversation per chat.** The state key is the chat JID; a second customer in another chat has their own.
- **The start keyword restarts, always.** It never resumes and never opens a second record.
- **Changing the questions mid-collection stops it.** The node compares the schema it saved with the current one
  and refuses to mix them.
- **The same message twice is ignored.** The last handled message id is in the state, so a retried webhook does
  not send a second question.
- **Memory is required for a multi-step conversation.** Without the Memory step the node still answers, but every
  message starts from nothing.
- **No buttons.** WhatsApp in this API sends no interactive buttons; the choice type matches typed replies only.
- **Groups:** a group chat has one state, so a collection started in a group is shared by everyone in it. Run
  collections in direct chats.
- **Banned numbers are dropped silently.** Nothing errors. A banned `forward_number` is emptied and its line skipped, banned entries are removed from the forward list before sending, and in direct mode the banned destination is removed from the destinations. The customer still gets the confirmation, the group is not filtered, and the only evidence is that the destination is missing from `forward_jids`.
- **Sends are back to back.** The completion message and the two forwards go out immediately; a flow is aborted at
  50 seconds, so keep the forward list short.

## Where it fits

The flow is Webhook → JS Code → Find record → Get all records → JS Code 2 → **Order Collector** → IF → Update a
record / Create a record → JS Code 1 → Response. The collector is the only node that talks to Whats360, so the
four send nodes the flow used before (`Guard_DELETED`, `Send_Text_Message_DELETED`, `Send_Text_Message_1_DELETED`,
`Send_Text_Message_2_DELETED`) are gone.
