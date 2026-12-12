# Blueprint - Three Nodes

Blueprint for ViaSocket · Arabic version: [blueprint-three-nodes-ar.md](blueprint-three-nodes-ar.md) · How templates and blueprints work here: [README.md](README.md)

> ⚠️ إرسال فردي: رقم واحد ورسالة واحدة. ممنوع تستخدمها لقايمة مستلمين، لأنها بتبعت ورا بعضها من غير فواصل. للإرسال الجماعي استخدم نود الحملات.
>
> ⚠️ Single send only: one recipient, one message. Do not use with a recipient list, sends fire back to back with no spacing. Use the campaign action for bulk sends.

Three send nodes in one flow, on two connections and three devices: the first node sends from one
device of the second account, the second node sends from a second device on that same connection, and
the third node sends from a device of the first account. One flow, two accounts, three sending
numbers, and the device chosen per node, including two different devices inside the same connection.

No API keys, no connection ids, no device ids, no real numbers. The placeholders are obviously fake:
`201030741766` for a number, `ab12cd34ef56` for a device id. The accounts and devices are described by
their role, not by their labels in any real account.

---

## What you build

1. Webhook trigger (ViaSocket)
2. Send Text Message — connection B (second account), device 1 of that account
3. Send Text Message — connection B (second account), device 2 of that account
4. Send Text Message — connection A (first account), its own device

Nodes 2 and 3 share a connection and still send from two different devices. That is the part people
get wrong: the connection decides which account, the Device field decides which number of that account,
and both are set per node.

---

## Node 1 - the webhook trigger (Whats360 Webhook)

* Copy the **Webhook URL** it shows. Post anything to it to start the flow.
* It holds no connection and no account field. To start the flow from a real Whats360 message, create
  the webhook row in Whats360 on **Webhooks**: direction **إرسال بيانات (عند الإرسال)**, paste the URL,
  tick **رسالة واردة**, save, turn it on. Every label, in order:
  [Whats360 Webhook](../docs/triggers/new_incoming_message.md).

---

## Nodes 2, 3 and 4 - three sends, two connections, three devices

| | node 2 | node 3 | node 4 |
|---|---|---|---|
| Connection | **connection B** (second account) | **connection B** (second account, same as node 2) | **connection A** (first account) |
| Device | **device 1 of account B** | **device 2 of account B** | **the device on account A** |
| Chat ID | `201030741766` | `201030741766` | `201030741766` |
| Message | `Sent from account B, device 1.` | `Sent from account B, device 2.` | `Sent from account A.` |

How to pick the connection on each node: in the **Connection** field, click the connection itself, the
one showing the key or the email. That opens the list of every connection on this plug; pick one and
save, and it is stored on that node only. The chip next to it opens a rename box for the connection,
not the choice of connection.

How to pick the device: the **Device** field is a required single-select over every device on the
account that node's connection belongs to, so the list changes with the connection. Two nodes on the
same connection can still hold two different devices.

Name the messages after the sending account and device while you build, as above. Then the recipient's
inbox tells you which node sent what, which is how this blueprint proves itself.

---

## What the run showed

**Two connections and three devices in one flow, in one run.** All three send steps were green in a
single run, and the three messages arrived in the recipient's inbox in this order, each from a
different sender: the first from the second account's connection on that account's first device, the
second from the same connection on that account's second device, and the third from the first
account's connection on its own device.
*How we know:* one run of this flow, three green send steps, three delivered messages read in the
recipient's inbox in that order with a different sender number on each.

What that proves, and why this blueprint exists:

- **Three send nodes in one flow.** Each one sends once, to one recipient. They are not a loop.
- **Two connections in one flow.** A flow is not tied to a single account: the connection is stored per
  node.
- **Three devices.** Two of them sit on the same connection, so "one account, one sending number" is
  not a rule either: the Device field is per node.
- **Three separate threads at the recipient.** A message that arrives from a different sending number
  arrives in a different thread, even when the recipient is the same person.

## Before you rely on it

- The three sends fire back to back with no spacing, and a flow is aborted at 50 seconds. This
  demonstrates connections and devices; it is not a way to reach a list.
- A node cannot receive. Only Whats360 Webhook receives; all three send nodes read the Whats360 Webhook's payload.
- If a recipient equals the sending device's own number, the message lands in that account's self chat.
- If you send the same text from several numbers to one recipient, expect several threads and several
  notifications. That is the point here, and it is also why bulk belongs in a campaign.
- **Whats360 Webhook has no connection field of its own.** It appears bound to the plug's default
  connection, so several connections across the send nodes is proven, while "receive on one connection
  and send on another" is not. Do not build on that until it is tested.
  *How we know:* the Whats360 Webhook's form carries no connection picker; the send nodes do.

---

## Sources

- [The plug at a glance](../docs/reference/plug-overview.md) — the connection model in full.
- [The node map](../docs/reference/node-map.md) — the seven nodes and what each hands on.
