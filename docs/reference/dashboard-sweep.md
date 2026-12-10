# Dashboard and API sweep: what else the surface can do

A pass over the Whats360 dashboard, its webhook settings and its documented API, looking for uses the
plug does not spell out. Everything here is built on endpoints and events that already exist and are
documented; nothing is proposed that the documentation does not show.

## Coverage today

The API documents 22 endpoints. The plug has 22 actions and covers all of them except
`/instances/qr-page`. It has five triggers: one for each of the four documented webhook events
(incoming message, outgoing message, send failure, subscription ending) plus the numbered option
reply trigger built on the incoming event.

## Uses a builder can assemble today, with no new items

1. **Ask a question, then quote the answer.** Numbered options sends the question; the reply trigger
   matches the answer; a send action quotes the original message text through the quote reference
   field. Three existing pieces, one conversation.
2. **Preflight a campaign.** Get Device Status before Start Campaign in the same flow, so a campaign
   is not started against a device that is not connected. Both actions exist; the order is the
   builder's.
3. **Delivery reporting.** Outgoing message and send failure events feed a sheet or a ticket. The
   payload carries the message id, so a sheet keyed on it stays free of duplicates. Whether the
   send-failure event fires is unproven (see build-decisions.md), so a report built on it alone
   cannot be trusted yet.
4. **Duplicate guard.** Every webhook event carries a message id. A filter on it stops a redelivered
   event from being processed twice, which matters because the webhook has no signature and cannot be
   verified.
5. **Group questions.** The incoming payload carries is_group and the chat JID, so a numbered question
   can run in a group; the trigger matches the reply the same way. Not tested in a group.

## One limitation worth writing down for builders

Each trigger in the plug has its own webhook URL, and Whats360 registers a webhook per event with one
URL. One Whats360 webhook therefore feeds one flow. Two flows that both want incoming messages need
two webhook entries in the dashboard, not one. This is a platform shape, not a plug choice, and it is
marked platform-specific.

## Candidate additions, not built

1. **Get Device QR Page** (`/instances/qr-page`). The endpoint is documented as an interactive QR page
   opened in a browser. It is the one documented endpoint with no action. What it returns is not
   documented per endpoint ("fields inside response are not documented"), so an action could only
   pass the response through and label its fields unproven. Worth building only if a builder actually
   wants to hand the QR page link to a customer; otherwise it adds an action whose output nobody can
   describe.
2. **A scheduled trigger for device connectivity** built on the `/instances` list endpoint, so a flow
   can warn when a device drops. This is a real capability the platform supports (scheduled triggers
   poll a list endpoint), and it is a different thing from polling for subscription state, which was
   ruled out because the docs name no endpoint that reports it. It needs the product owner's decision:
   polling a list endpoint on a schedule spends requests, and a device going offline is not the same
   event as a subscription ending. Not built, not proposed as decided.
