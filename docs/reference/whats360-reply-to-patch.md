# Patch: optional reply-to on Whats360 `GET /api/v1/send-text`

Status: **not shipped**. This is the change for the Whats360 API side. The plug field stays out until the parameter is live.

## Contract

- Parameter: `reply_to` (string, optional). Query string, same place as `jid` and `msg`.
- Value: the `id` of an existing message **in the same chat** (`jid`). Both ids that the incoming webhook delivers work: `body.message.id`.
- Absent or empty: the handler takes exactly the path it takes today. No other change to the response.
- Present and valid: the message is sent as a quoted reply to that message.
- Present and invalid: HTTP 400, body `{"success": false, "error": "<reason>"}`, nothing sent. Reasons:
  - `reply_to is not a valid message id` — not a non-empty string, or not the id shape the store uses (letters and digits, 8-64 chars).
  - `reply message not found in this chat` — no message with that id under this `instance_id` and `jid`.
  - `reply_to is not supported for this chat type` — reserved for group/status chats if you decide not to allow it there.

Idempotency and rate limiting are unchanged; a reply is one send like any other.

## Lookup rules

1. Resolve `instance_id` first, exactly as today.
2. Normalise `jid` exactly as today (the plug now sends a full JID, but old callers still send numbers).
3. Look the id up **scoped to that instance and that chat**: `messages where instance_id = ? and chat_jid = ? and message_id = ?`. Scoping matters: an unscoped lookup would let a caller quote a message from another chat or another tenant on the same token.
4. Store what is needed for the quote at send time: the message key (id, `remoteJid`, `fromMe`), the sender, and a short excerpt of the content.

## Drop-in for a PHP/Laravel handler (adapt names to the real class)

```php
// app/Http/Controllers/Api/SendTextController.php  (shape of the existing handler)
public function sendText(Request $request)
{
    $instanceId = $request->query('instance_id');
    $jid        = $request->query('jid');
    $msg        = $request->query('msg');
    $replyTo    = trim((string) $request->query('reply_to', ''));

    // ... existing validation and the existing device/session resolution, unchanged ...

    $quoted = null;
    if ($replyTo !== '') {
        if (!preg_match('/^[A-Za-z0-9]{8,64}$/', $replyTo)) {
            return response()->json(['success' => false, 'error' => 'reply_to is not a valid message id'], 400);
        }

        // scoped to this instance AND this chat - never a global lookup
        $quoted = Message::where('instance_id', $instanceId)
            ->where('chat_jid', $jid)
            ->where('message_id', $replyTo)
            ->first();

        if (!$quoted) {
            return response()->json(['success' => false, 'error' => 'reply message not found in this chat'], 400);
        }
    }

    // when $quoted is null this array is exactly what the current code sends
    $options = $quoted ? ['quoted' => [
        'key'      => ['remoteJid' => $jid, 'fromMe' => (bool) $quoted->is_from_me, 'id' => $quoted->message_id],
        'message'  => $quoted->raw_message,      // the stored proto/JSON of the quoted message
        'sender'   => $quoted->sender_jid,
    ]] : [];

    // existing send call, with $options appended as the last argument
    $result = $this->session($instanceId)->sendText($jid, $msg, $options);

    return response()->json(['success' => true, 'message' => 'Message sent successfully!', 'response' => $result]);
}
```

The only structural change is the `$quoted` block plus the `$options` argument. With `reply_to` absent, `$options` is `[]`, which is what the current call effectively passes.

## Test cases for the API side

1. `reply_to` absent — response byte-identical to today, message arrives unquoted. (regression)
2. `reply_to` = a real id from that chat — WhatsApp shows the quote block with the original text.
3. `reply_to` = an id from a **different** chat on the same device — 400 `reply message not found in this chat`, nothing sent.
4. `reply_to` = an id from another tenant's device — 400, nothing sent. (isolation)
5. `reply_to` = `""` — treated as absent, message sends unquoted.
6. `reply_to` = `abc` (too short / bad shape) — 400 invalid id, nothing sent.
7. `reply_to` = a valid-shaped id that does not exist — 400 not found, nothing sent.
8. `reply_to` with a media message quoted — quote renders with the media thumbnail.
9. Existing callers that send a bare number as `jid` still work, with and without `reply_to`.
10. Rate limit and the 463 restriction path behave the same with `reply_to` present.

## What happens on the plug side once it ships

1. Add an optional field `reply_to` to Send Text Message, Send Image, Send Video, Send Audio and Send Document: label `Reply to Message ID`, help "Takes the message id from the New Incoming Message trigger (body.message.id). Leave empty to send a normal new message." Not required.
2. Pass it through in `params` only when non-empty.
3. Dry run, publish, then one real send to the fixed test recipient quoting A5BAD2A95C17ADA29CBFAB0E92B76886 and a visual check that the quote renders in the dashboard and on the phone.
4. Until step 3 passes, no field is published and no description claims reply support.
