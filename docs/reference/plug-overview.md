# The plug at a glance

<!-- hand-added page, written for the documentation freeze of 2026-12-11. -->

What this ViaSocket app is, how a connection to it works, where the webhook URL comes from, and where
to get help. Every other page in this repo goes deeper; this one is the front door.

Arabic: [plug-overview-ar.md](plug-overview-ar.md).

## What it is

**Whats360 — WhatsApp API** on ViaSocket: send WhatsApp messages from your own Whats360 device
inside a flow, and react to the messages that arrive on it.

- Marketplace: https://viasocket.com/integrations/whats360
- App id `<ROW_ID>` · slug `whats360` · org <ORG_ID> · audience Public
- 26 actions and 5 triggers, in Communication / Marketing / Notifications / Commerce
- The public listing at https://viasocket.com/integrations/whats360 shows 25 actions while the plugin definition holds 26; the page catches up when viaSocket refreshes the listing.
- Site: https://whats360.live
- Support: https://whats360.live/user/tickets · support WhatsApp +201030741766

Nothing is hosted by us: the message goes out from your own Whats360 account and device, and the
webhook events come from Whats360 to the flow. The plug is the bridge.

## How a connection works

**One ViaSocket connection is tied to a single Whats360 account. That account may hold several
devices, and the sending device is chosen per send action. A flow can use more than one connection,
one per node, so a flow can send from two different Whats360 accounts. Each node stores the
connection you pick for it.

*How we know:* two Google Sheets nodes on two different Google accounts in one flow ran green in a
single run and each returned its own account's data, and two Whats360 nodes in one flow each saved a
different connection reference. The earlier claim that a flow runs on one account came from a misread
of the builder, not from a test.

- The connection is Basic: a token plus a device id from Whats360. You make it once per account, on
  the first node you add, and reuse it on every node after that.
- The Device field on an action is a required single-select over every device on that account, so one
  flow can send from a different device on each node. Measured: one flow run sent from two different
  devices at once and the recipient saw two separate threads, one per sending number.
- There is no flow-level connection selector: the connection is a property of each node. On an account
  with two Whats360 accounts connected, both appear in the node panel, but the stored connection is
  chosen per node, and ViaSocket registers the pick per node rather than per flow.
- A node cannot receive. Only a trigger receives; every flow starts at Whats360 Webhook.

## Getting the webhook URL

The URL a store or a server posts to is the Whats360 Webhook's own URL, and it is produced by Whats360 Webhook, not
by any action:

1. Add Whats360 Webhook to the flow (Whats360 Webhook, or a generic webhook trigger). The node makes its own
   URL and holds no connection; the account is bound by the Whats360 webhook row you create, so the
   [setup steps](../triggers/new_incoming_message.md) are required. The node makes its own
   URL and holds no connection; the account is bound by the Whats360 webhook row you create, so the
   [setup steps](../triggers/new_incoming_message.md) are required.
2. Copy the Webhook URL the step shows.
3. In Whats360, open **Webhooks** from the left menu, click **New**, choose the **Incoming message**
   event, paste the URL, save, and switch the webhook on with its **Activate** switch.
4. Post a test event, then run the flow once to see the payload the next node will read.

Whats360's `hookurl` field only records an address; it does not forward events. A whats360.live URL
therefore cannot stand in for Whats360 Webhook, and Whats360 sends X-Webhook-Signature: sha256=<hex>, an HMAC-SHA256 of the raw request body keyed by the webhook Secret, so treat
every webhook body as data rather than as proof of origin.

## What is in the app

**The seven you build flows with** (see [node-map.md](node-map.md)): Whats360 Webhook, Whats360
Order Alert, Send Text Message, Send Image, Send Video, Send Audio, Send Document.

**Campaign actions:** Create Campaign, Add Campaign Recipients, Start Campaign, Pause Campaign,
Resume Campaign, Stop Campaign, Delete Campaign, List Campaigns, Get Campaign Status. Bulk sending
lives here: campaign sends are paced on Whats360's side, and Add Campaign Recipients takes a whole
list in one call.

**Device actions:** Create Device, Connect Device, Disconnect Device, Delete Device, List Devices, Get
Device Status, Get Device QR Code.

**Numbered options:** Send Numbered Options (action) and Numbered Option Reply (trigger), plus Match
Numbered Reply, which matches a reply against a keyword map.

**Other triggers:** Outgoing Message Sent, Message Send Failed, Subscription Ending, Numbered Option
Reply.

## The one rule to read before building

> ⚠️ إرسال فردي: رقم واحد ورسالة واحدة. ممنوع تستخدمها لقايمة مستلمين، لأنها بتبعت ورا بعضها من غير فواصل. للإرسال الجماعي استخدم نود الحملات.
>
> ⚠️ Single send only: one recipient, one message. Do not use with a recipient list, sends fire back to back with no spacing. Use the campaign action for bulk sends.

The five send actions deliver back to back with no spacing, a flow is aborted at 50 seconds, and
there is no loop node. A recipient list belongs in a campaign.

## Known limits

- Reply to a specific message is not supported: the Whats360 send endpoint has no reply parameter and
  the server code is closed to changes. The Quote Reference field quotes the incoming text above the
  reply, which is the closest the API allows.
- Whats360's webhook dialog offers an optional Secret described as being for verifying the request
  source, but Whats360 sends it as X-Webhook-Signature: sha256=<hex> (an HMAC-SHA256 of the raw body keyed by that Secret), so Whats360 Webhook can verify it. Use
  `body.message.id` as the duplicate guard.
- An unknown `instance_id` is rejected: a send answers `400 {"error":"instance not found"}` and
  `instances/status` answers `404` with the same message. Verified 29 December 2026; nothing falls
  back to another device.
- 403 is documented only as "limit reached (messages or requests)"; the docs do not separate an
  expired subscription from an exhausted package.

## Where to go next

| you want | read |
|---|---|
| the nodes and the order they run in | [node-map.md](node-map.md) |
| every field of every item, with an example | [field-reference.md](field-reference.md) |
| Whats360 Webhook and the five send actions field by field, with the mapping table | [incoming-message-and-send-actions.md](incoming-message-and-send-actions.md) |
| what the plug does about failures and subscription state | [subscription-and-failure-signals.md](subscription-and-failure-signals.md) |
| blueprints you can rebuild by hand | [../templates/README.md](../templates/README.md) |
| the flow nodes documented end to end | [../nodes](../nodes) |
