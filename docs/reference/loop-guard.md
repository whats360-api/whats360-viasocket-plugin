# The reply loop and the guards that stop it

Written 2026-12-12 after a live incident on the Whats360 plug (rowytqjdijwn, org 20642). This replaces the earlier warning-only note. Every fact below was read from the live surfaces: flow run logs, webhook payloads, the dashboard inbox, and the published action code.

## What happened

Two flows on two devices answered each other inside one WhatsApp group (120363432307686626@g.us, named تست وركفلو), and neither stopped.

- Flow scriACRahzgb (Chatbot keyword reply test) runs on device device_mvwo1frf (01030741766, the 66 number), connection basicsXUDFVU_rowytqjdijwn (de7).
- Flow scrikxufVrsh (Group Sender keyword reply test) runs on device whats360user (01154257224, the 011 number), connection basicr1lH6gr_rowytqjdijwn (d6d).

Run counts read from the flows list that day: Chatbot 101 runs, Group Sender 171 runs (45 errors), Trigger Test 373. The Group Sender run history showed 19 runs, all stamped 08:37, the first at 08:37:16, each Group Sender step completing in about 4.4 s.

## Payload evidence

Trigger payload of the 08:37:16 run of scrikxufVrsh, field values verbatim:

    body.event               = message_incoming
    body.instance_id         = whats360user
    body.message.chat_jid    = 120363432307686626@g.us
    body.message.content     = وعليكم السلام ورحمة الله وبركاته
    body.message.id          = 3EB035A6FD5E4612368432
    body.message.is_from_me  = false
    body.message.is_group    = true
    body.message.sender_jid  = 211883739074807:7@lid
    body.message.sender_name = (empty)
    body.message.source      = (empty)
    body.message.timestamp   = 2026-12-12T06:37:16Z
    body.phone               = 201154257224

The same run send response from the Group Sender node:

    response.id          = 3EB023BB2E761256C1E174
    response.chat_jid    = 120363432307686626@g.us
    response.sender_jid  = 201154257224:1@s.whatsapp.net
    response.content     = > وعليكم السلام ورحمة الله وبركاته / @201030741766 وعليكم السلام ورحمة الله وبركاته
    response.is_from_me  = true
    response.is_group    = false
    response.timestamp   = 2026-12-12T06:37:23Z

Why that sustains a loop:

1. The inbound that re-fired the flow carried a greeting reply as its content, seven seconds before the node own send. It looked like a normal inbound: is_from_me false, sender a @lid handle, sender_name empty.
2. That text matches the keyword السلام عليكم in his rules, because the configured reply is وعليكم السلام ورحمة الله وبركاته and contains the keyword substring. A reply that repeats the keyword it answers always re-matches.
3. The row feeding this flow subscribed to incoming and outgoing events. Whats360 sends no signature, so a re-delivered copy cannot be told from a fresh message; the only documented duplicate guard is body.message.id, and the echo carried a different id from the send.
4. Two devices in one group, each answering the other greeting, sustain the loop with no user input.

The dashboard inbox showed the result: in the group, 32 outgoing bubbles marked API with the reply text, and 8 bubbles attributed to +211883739074807:7, all stamped 8:37, 99+ unread.

## The guards now in the actions

Both run before any keyword matching, and both read the mapped field first and fall back to context.req.body.message, because the node panel does not render every field.

Chatbot (row41he6p0oy, V13, rowr9vlfvfyq):

    var __grpRaw = is_group;
    if (__grpRaw === undefined || __grpRaw === null || __grpRaw === '') { try { __grpRaw = context.req.body.message.is_group; } catch (e) {} }
    var __jidStr = String(jid == null ? '' : jid);
    var __grp = __grpRaw === true || String(__grpRaw == null ? '' : __grpRaw).trim().toLowerCase() === 'true' || /@g\.us$/.test(__jidStr);
    if (__grp) { return { skipped: true, reason: 'group message; this chatbot answers 1:1 chats only' }; }

Group Sender (rowq7a4i4y6x, V20, rowf1o939i2e):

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

Rows: every row that feeds a flow must subscribe to the incoming event only. The create form event tiles are a multi-select and the default is the outgoing tile, so a row created without clearing that default carries both and re-creates the loop.

## How the guard was proved without sending anything

The published perform was taken from the API and executed against synthetic payloads with the HTTP client stubbed, so a send attempt is recorded instead of performed.

| payload | output | send calls |
| --- | --- | --- |
| group jid, is_group true, content السلام عليكم | {skipped:true, reason: group message; this chatbot answers 1:1 chats only} | 0 |
| 1:1 jid, is_group false, content zzz no match | {} (no reply) | 0 |
| 1:1 jid, is_group false, content السلام عليكم | reaches matching | 1, to /api/v1/send-text |

The third case is the control: the guard does not over-block and the keyword path still fires. The same method per media keyword showed each reaching its own endpoint: السعر to send-text, صورة to send-image, شحن to send-doc, معاينة to send-video, استرجاع to send-audio then send-text.

## Still unproven

One real inbound to the 011 device producing exactly one reply, run count 1, and nothing further for two minutes. The proof above is deterministic but it is not a live run.
