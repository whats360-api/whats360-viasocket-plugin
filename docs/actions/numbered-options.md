# Numbered options: send a question, match the reply

Design spec for the pair of components that lets a flow ask a question with numbered choices and act
on the customer's answer. It is written so it can be built on ViaSocket and reused on Zapier, Make
and n8n with the same field names.

Why numbered options and not buttons: Whats360's API has no button, interactive or poll message type.
A numbered list in the message body is the only shape the API can send. The plug says so in the field
help and never presents this as buttons.

## The action: Send Numbered Options

Inputs, in form order:

| Field | Notes |
| --- | --- |
| Recipient | Phone number with country code or full JID. Same validation as the other send actions. |
| Question text | The customer's own words. Nothing is hardcoded, in Arabic or English. |
| Options | An ordered list. Each entry is a label the customer sees, e.g. 1) شحن, 2) الشحنة. The action numbers them in list order. |
| Keyword to reply map | Per option, the keywords that count as that answer. |
| Matching mode | Three values, labelled in Arabic: تحتوي على الكلمة (default), كلمة كاملة, الرسالة كلها. The default is the dashboard's own default. |
| Variables | {name} and {phone} are substituted into the question text from the recipient record. |
| Min / max delay seconds | The action sends between these two delays, so a batch of alerts does not arrive in the same second. |
| Catch-all label | الرد على أي رسالة أخرى: the label used when no option matches. |
| Storage | Google Sheets: the sheet and tab where the open question is recorded. Stated next to the field, not in a footnote. |

Behaviour:
- The question is sent, and the open question is written to storage keyed by the recipient: question
  id, options in order, the keyword map, the matching mode, and the catch-all label.
- Matching is first match in list order, and the field help says so.
- If nothing matches, the reply is labelled with the catch-all label rather than dropped, and the
  action's output says the answer was not matched. There is no silent success.

## The trigger: Numbered Option Reply

Fires on an incoming message and matches it against the open question stored for that recipient.
Outputs the matched option label, its index, whether it matched, and the raw reply text. When no open
question exists for the sender, the trigger does not fire.

## Storage is external, and the plug says so

The matching needs somewhere to hold the open question between the send and the reply. The plug names
Google Sheets as that place, next to each field that depends on it, in both languages. It does not
imply the platform stores the state.

## Platform notes

- ViaSocket: the action is a write action, so a dry run reports it as write_not_run; the reply trigger
  is a hook trigger whose performlist matches against the stored question. Field help lives in the
  input JSON blocks map.
- Zapier: the same two components map to a write action plus a REST hook with a filter step.
- Make: a module plus an instant webhook with a router.
- n8n: an HTTP Request node plus a Webhook node with a Switch on the matched index.

## Not built yet

This is a spec, not a published component. Nothing in it has been added to the plug.
