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
`201234567890` for a number, `ab12cd34ef56` for a device id. The accounts and devices are described by
their role, not by their labels in any real account.

---

## What you build

1. Webhook trigger (ViaSocket)
2. Send Text Message — connection A, device 1 of account A
3. Send Text Message — connection B, device 1 of account B
4. Send Text Message — connection B, device 2 of account B

Nodes 3 and 4 share a connection and still send from two different devices. That is the part people
get wrong: the connection decides which account, the Device field decides which number of that account,
and both are set per node.

---

## Node 1 - the webhook trigger

* Copy the **Webhook URL** it shows. Post anything to it to start the flow.

---

## Nodes 2, 3 and 4 - three sends, two connections, three devices

| | node 2 | node 3 | node 4 |
|---|---|---|---|
| Connection | **connection A** (first account) | **connection B** (second account) | **connection B** (second account, same as node 3) |
| Device | **device 1 of account A** | **device 1 of account B** | **device 2 of account B** |
| Chat ID | `201234567890` | `201234567890` | `201234567890` |
| Message | `Sent from account A.` | `Sent from account B, device 1.` | `Sent from account B, device 2.` |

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

## What it demonstrates

- **Three send nodes in one flow.** Each one sends once, to one recipient. They are not a loop.
- **Two connections in one flow.** A flow is not tied to a single account: the connection is stored per
  node.
- **Three devices.** Two of them sit on the same connection, so "one account, one sending number" is
  not a rule either: the Device field is per node.
- **Three separate threads at the recipient.** A message that arrives from a different sending number
  arrives in a different thread, even when the recipient is the same person.

---

## Before you rely on it

- The three sends fire back to back with no spacing, and a flow is aborted at 50 seconds. This
  demonstrates connections and devices; it is not a way to reach a list.
- A node cannot receive. Only the trigger receives; all three send nodes read the trigger's payload.
- If a recipient equals the sending device's own number, the message lands in that account's self chat.
- If you send the same text from several numbers to one recipient, expect several threads and several
  notifications. That is the point here, and it is also why bulk belongs in a campaign.

---

## Sources

- [The plug at a glance](../docs/reference/plug-overview.md) — the connection model in full.
- [The node map](../docs/reference/node-map.md) — the seven nodes and what each hands on.
