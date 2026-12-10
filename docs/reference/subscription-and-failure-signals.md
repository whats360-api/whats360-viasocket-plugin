# Subscription state and send failures: what the plug does and why

Scope: how the Whats360 plug reports an ended subscription and a refused send, what the Whats360
documentation does and does not state, and how the same decisions carry to Zapier, Make and n8n.

## 1. The documented error codes

Whats360's API documentation lists exactly these HTTP codes for its endpoints: 400, 401, 403, 404,
463, 500. The only meaning given for 403 is "limit reached (messages or requests)". There is no
separate code for an expired subscription, an exhausted package, a plan quota, or a rate limit, and
no fixed response strings are documented for any of them. The API reference has no endpoint that
reports subscription state or remaining quota.

The documentation's own notes file on errors is headed as user-supplied technical notes that were
not independently verified. Anything in it is treated as unproven.

## 2. The in-band failure signal (all send actions)

Every send action (Send Text Message, Send Image, Send Video, Send Audio, Send Document) wraps its
request in a catch block that, on failure, rewrites the error message to carry:

- the HTTP status Whats360 returned, and
- the server's own message or error text, verbatim.

For 403 the message adds one sentence: the documentation gives 403 only as "limit reached (messages
or requests)" and does not say whether the cause is an expired subscription, an exhausted package or
another limit.

Nothing is mapped, guessed or paraphrased. The action fails, and the flow's error path sees the
status and the server text. The plug never claims to name the cause.

The same sentence is repeated in the recipient field help of every send action, in English and
Arabic, so a builder reads it while filling the form rather than after a failure.

## 3. The subscription warning (Subscription Ending trigger)

The trigger fires on Whats360's own "subscription ending" webhook event (انتهاء اشتراك) for the bot
the builder selects. This is the only subscription signal the product exposes, and it is the one a
customer subscribes to. Payload fields match the other Whats360 webhook events: phone (the bot's own
number), sender name, message, message id, chat JID, timestamp, media URL, instance id.

The trigger's description states the documented-codes limitation in English and Arabic: 403 alone
means "limit reached", the docs do not separate an expired subscription from an exhausted package,
and the API has no documented status endpoint.

There is no polling. No action or trigger calls an instances/status endpoint; no flow is asked to
loop on a timer to discover subscription state.

## 4. Unproven, and recorded as unproven

- Whether Whats360's "Send failure" webhook event fires when a send times out. Tested: a send to a
  4-digit JID returned HTTP 500 with a send-timeout message, reproduced three times; Whats360 made
  zero delivery attempts to any registered webhook and its request log stayed empty. A configured
  webhook is therefore not evidence that the platform will call it.
- Whether a successful outgoing message fires the outgoing event on a webhook that has both events
  selected. Tested once; it did not fire. Not generalised.
- The exact conditions under which the subscription-ending event is emitted. The documentation does
  not name them, so the plug does not describe them.
- Any per-plan quota, rate limit or response wording. Not documented.

## 5. Reuse on other automation platforms

The pattern is platform-independent: one webhook trigger on the product's own subscription event,
and one error path per write action that passes the status and server text through untouched.
- Zapier: the same trigger maps to a REST hook on the subscription event; the error path is the
  action's thrown error, whose message must carry the status and server text.
- Make: an instant webhook plus a module that throws a custom error built from the response status
  and body.
- n8n: a Webhook node trigger, and an HTTP Request node with "never error" off plus a following
  node that surfaces the status and body.

Platform-specific notes for ViaSocket only: the action code runs as a JS `perform` block, and errors
surface through the plug's `errorComponent`; the developer API authenticates with a bearer token and
requires the `x-dh-agent-via` and `x-dh-agent-skill` headers; field help lives in the input JSON
`blocks` map, and patching a field creates a new version that needs a dry run before publish.
