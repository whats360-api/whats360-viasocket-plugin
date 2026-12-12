# The reply loop and the guards that stop it

Written 2026-12-12 after a live incident on the Whats360 plug (`rowytqjdijwn`, org 20642).
It replaces the earlier warning-only note. Everything below was read from the live surfaces: the
flow run log, the webhook payloads, the dashboard inbox, and the published action code.

## What happened

Two flows on two devices answered each other inside one WhatsApp group
(`120363432307686626@g.us`, named "تست وركفلو"), and neither stopped.

- Flow `scriACRahzgb` ("Chatbot keyword reply test") runs on device `device_mvwo1frf`
  (01030741766, the 66 number), connection `basicsXUDFVU_rowytqjdijwn` (de7).
- Flow `scrikxufVrsh` ("Group Sender keyword reply test") runs on device `whats360user`
  (01154257224, the 011 number), connection `basicr1lH6gr_rowytqjdijwn` (d6d).

Run counts read from the flows list on the day: Chatbot 101 runs, Group Sender 171 runs
(45 of them errors), Trigger Test 373. The Group Sender's own run history showed 19 runs, all
stamped 08:37, the first at 08:37:16, each Group Sender step completing in about 4.4 s.

## The payload evidence

Trigger payload of the 08:37:16 run of `scrikxufVrsh`, read from the run log, field values verbatim:

```
body.event               = "message_incoming"
body.instance_id         = "whats360user"
body.message.chat_jid    = "120363432307686626@g.us"
body.message.content     = "وعليكم السلام ورحمة الله وبركاته"
body.message.id          = "3EB035A6FD5E4612368432"
body.message.is_from_me  = false
body.message.is_group    = true
body.message.sender_jid  = "211883739074807:7@lid"
body.message.sender_name = ""
body.message.source      = ""
body.message.timestamp   = "2026-12-12T06:37:16Z"
body.phone               = "201154257224"
```

The same run's Group Sender response (what the node itself sent):

```
response.id           = "3EB023BB2E761256C1E174"
response.chat_jid     = "120363432307686626@g.us"
response.sender_jid   = "201154257224:1@s.whatsapp.net"
response.content      = "> وعليكم السلام ورحمة الله وبركاته\n@201030741766 وعليكم السلام ورحمة الله وبركاته"
response.is_from_me   = true
response.is_group     = false
response.timestamp    = "2026-12-12T06:37:23Z"
```

What that means, in order:

1. The inbound that re-fired the flow carried a greeting reply as its content, seven seconds
   before the node's own send. It was a normal-looking inbound: `is_from_me` false, sender a
   `@lid` handle, `sender_name` empty.
2. That text matches the keyword `السلام عليكم` in his rules, because the configured reply is
   `وعليكم السلام ورحمة الله وبركاته` and contains the keyword substring. A reply that repeats
   the keyword it answers will always re-match.
3. The row that fed this flow subscribed to both incoming and outgoing events. Whats360 sends no
   signature, so the flow cannot tell a re-delivered copy from a fresh message; the only
   documented duplicate guard is `body.message.id`, and the echo carried a different id from the
   send.
4. Two devices in the same group, each answering the other's greeting, is enough to sustain the
   loop without any user input.

The dashboard inbox showed the result plainly: in the group, 32 outgoing bubbles marked 🔌 API
with the reply text, and 8 bubbles attributed to `+211883739074807:7`, all stamped 8:37 ص,
99+ unread.

## The guards now in the actions

Both guards live in the action code, before any keyword matching, and both read the field first
and fall back to `context.req.body.message`.

The node panel renders all of the action's fields; it just leaves the unmapped ones empty, so a
panel that looks sparse is not evidence the action is missing fields. Two of those fields are
deliberately left unmapped on the Chatbot node: `is_from_me` and `is_group`. A mapped node input
hands the action the string `"false"`, which is truthy in a guard test and would drop every 1:1
reply. The guard reads the webhook body directly instead, where the values are real booleans.

Chatbot (`row41he6p0oy`, version V13, `rowr9vlfvfyq`):

```js
var __grpRaw = is_group;
if (__grpRaw === undefined || __grpRaw === null || __grpRaw === '') { try { __grpRaw = context.req.body.message.is_group; } catch (e) {} }
var __jidStr = String(jid == null ? '' : jid);
var __grp = __grpRaw === true
  || String(__grpRaw == null ? '' : __grpRaw).trim().toLowerCase() === 'true'
  || /@g\.us$/.test(__jidStr);
if (__grp) { return { skipped: true, reason: 'group message; this chatbot answers 1:1 chats only' }; }
```

Group Sender (`rowq7a4i4y6x`, version V20, `rowf1o939i2e`):

```js
var __in = incoming_jid, __fm = is_from_me, __src = source;
try { var __m = context.req.body.message;
  if (__in === undefined || __in === null || __in === '') __in = __m.chat_jid;
  if (__fm === undefined || __fm === null || __fm === '') __fm = __m.is_from_me;
  if (__src === undefined || __src === null || __src === '') __src = __m.source;
} catch (e) {}
var __inJid = String(__in == null ? '' : __in).trim();
if (!__inJid || __inJid !== String(jid).trim()) { return { skipped: true, reason: 'inbound chat is not the configured target group; no reply sent' }; }
if (__fm === true || String(__fm == null ? '' : __fm).trim().toLowerCase() === 'true') { return { skipped: true, reason: 'is_from_me true; no reply sent' }; }
if (String(__src == null ? '' : __src).trim().toLowerCase() === 'api:v1') { return { skipped: true, reason: 'source api:v1; no reply sent' }; }
```

Rows: every row that feeds a flow must subscribe to the incoming event only. The create form's
event tiles are a multi-select and the default is the outgoing tile, so a row created without
clearing that default carries both and re-creates the loop.

## How the guard was proved without sending anything

The published perform was taken from the API and executed against synthetic payloads with the
HTTP client stubbed, so any send attempt is recorded instead of performed. Three cases:

| payload | output | send calls |
| --- | --- | --- |
| jid `120363432307686626@g.us`, `is_group` true, content `السلام عليكم` | `{"skipped":true,"reason":"group message; this chatbot answers 1:1 chats only"}` | 0 |
| jid `201154257224@s.whatsapp.net`, `is_group` false, content `zzz no match` | the action's own 400: `Text or caption is empty and no keyword rule matched, so there is nothing to send. Fill Text or caption, or add a rule for this message.` | 0 |
| jid `201154257224@s.whatsapp.net`, `is_group` false, content `السلام عليكم` | reaches matching | 1, to `/api/v1/send-text` |

A no-match is not silent in the published V13: the action raises that 400 instead of returning an
empty result. On 12 December a real 1:1 inbound that matched no keyword failed exactly that way,
which is why the live proof needed a message that matches a rule.

The third case is the control: it shows the guard does not over-block and the keyword path still
fires. The same method, run per media keyword, showed each one reaching its own endpoint:
`السعر` → send-text, `صورة` → send-image, `شحن` → send-doc, `معاينة` → send-video,
`استرجاع` → send-audio then send-text.

## What is still unproven

One real inbound to the 011 device producing exactly one reply, run count 1, and nothing further
for two minutes. The guard proof above is deterministic but it is not a live run.

## The quote setting

Both actions carry `quote_reply`, labelled "اقتباس الرد / Quote the reply": a dropdown of
نعم (yes) and لا (no), default yes, optional. When it is on the action quotes the incoming
message it was given, so the flow owner maps nothing extra; when it is off the reply goes out
plain. It applies to the text path and to media captions, and to the audio follow-up message.

The older `quote` field is still there and still optional. It is only used as a fallback when the
incoming message is empty.

The working reference for the quote binding is the Group Sender node: its stored value is the
template `${context.req.body?.["message"]?.["content"]}`. Typing `body.message.content` into the
Chatbot node's quote box stores a literal string, not a reference, and the action then sends that
literal as the quote text. On 12 December that literal was in the Chatbot node for one run; it
did not cause the 400 that run returned (a no-match did), but it was still wrong.

## What the 66 device looks like in a payload

A message from the second device (01030741766, "66") arrives at the 011 account with
`sender_name` = `Whats360.live` and a `@lid` sender jid such as `211883739074807:7@lid`, not a
phone number. That is why the mutual reply loop read like a self-echo at first: both devices
present as the same app name. Use `chat_jid`, `is_from_me` and the device that sent the webhook
row, never `sender_name`, to tell who is who.

## Known minor gaps

- `quote_reply` help text is Arabic only. The label ("اقتباس الرد / Quote the reply") and the
  options ("نعم (yes)" / "لا (no)") are bilingual; the one-sentence explanation is not. It will be
  translated the next time these two actions get a version for another reason.

## Known minor gaps

- `quote_reply` help text is Arabic only. The label ("اقتباس الرد / Quote the reply") and the
  options ("نعم (yes)" / "لا (no)") are bilingual; the one-sentence explanation is not. It will be
  translated the next time these two actions get a version for another reason.
