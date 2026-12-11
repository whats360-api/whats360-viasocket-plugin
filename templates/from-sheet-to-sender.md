# Blueprint: From Sheet to Sender (Whats360 on ViaSocket)

Blueprint for ViaSocket · Arabic version: [from-sheet-to-sender-ar.md](from-sheet-to-sender-ar.md) ·
How templates and blueprints work here: [README.md](README.md)

> ⚠️ إرسال فردي: رقم واحد ورسالة واحدة. ممنوع تستخدمها لقايمة مستلمين، لأنها بتبعت ورا بعضها من غير فواصل. للإرسال الجماعي استخدم نود الحملات.
>
> ⚠️ Single send only: one recipient, one message. Do not use with a recipient list, sends fire back to back with no spacing. Use the campaign action for bulk sends.

A reference workflow: a webhook fires, the flow reads rows from a Google Sheet, and one send node per
row sends that row's message to that row's number.

This blueprint contains no API keys, no connection IDs, no device IDs and no real phone numbers.
Wherever a connection, a device, a spreadsheet or a number is needed, pick your own.

---

## What you build

Order of nodes:

1. Webhook trigger — ViaSocket
2. List Rows in Sheet — Google Sheets
3. Send Text Message (Whats360) — bound to row 1
4. Send Text Message (Whats360) — bound to row 2

Every row needs its own send node. Two rows means two send nodes; ten rows means ten send nodes.
That is the single most important thing to understand about this flow before you start.

The sheet has one row per recipient, with at least two columns: `phone` and `message`.

---

## Node 1 — the webhook trigger

* Trigger: ViaSocket webhook. Copy its URL and POST to it to start the flow.
* The webhook carries no data the flow needs; the rows come from the sheet.

---

## Node 2 — List Rows in Sheet

* App: Google Sheets, action List Rows in Sheet
* Connection: **pick your own Google account**
* Spreadsheet and Sheet: **pick your own** (the sheet that holds the `phone` and `message` columns)
* Leave the column-key option on so rows come back as named fields rather than a bare array.

The action returns the rows as `data`, an array in sheet order: `data[0]` is the first row,
`data[1]` the second, and so on.

---

## Nodes 3 and 4 — one send node per row

Common to every send node:

* Connection and Device: **pick your own Whats360 connection and device**
* Recipient: mapped from the row's `phone` column, never typed
* Message: mapped from the row's `message` column, never typed

The mapping path, node by node:

| Send node | Recipient maps from | Message maps from |
|-----------|---------------------|-------------------|
| Send Text Message (row 1) | `List_Rows_in_Sheet` → `data` → `[0]` → `phone` | `List_Rows_in_Sheet` → `data` → `[0]` → `message` |
| Send Text Message 1 (row 2) | `List_Rows_in_Sheet` → `data` → `[1]` → `phone` | `List_Rows_in_Sheet` → `data` → `[1]` → `message` |

In the editor that path is the mapping icon inside the field: **Actions → List_Rows_in_Sheet → data →
data[n] → column**. Typing `{{...}}` into the field sends it literally and the API rejects the value.

---

## The two rules that decide whether this flow works

**The recipient must be a real number for that row.** A row whose `phone` cell is empty, or holds text
that is not a number, fails at that send node; the other rows still run.

**A recipient that equals the sending device's own number lands in that account's self chat.** The
send succeeds and returns a message id, but the message goes to the account talking to itself, not to
a customer. This was observed on a real run: the row's recipient matched the sending device's own
number, the returned `chat_jid` was that same number, and the returned `is_from_me` was `true`. Before
you trust a sheet, make sure no row's number is the sending device's own.

---

## Timing and limits, as measured

- **The send actions ignore the account's own spacing.** Whats360 has a safety setting that spaces
  outgoing messages 3 to 7 seconds apart. The send nodes do not respect it: five sends in one run
  landed inside three seconds, two of them in the same second, taken from the timestamps Whats360
  returned in each node's own response.
- **A flow is aborted at 50 seconds.** The platform cuts a run off at 50 seconds, and one flow record
  from our tests carried `timeout: 58000` ms, so plan for 50 and treat that as the outer bound. A long
  sheet walked one send node at a time cannot finish in a single run: plan the row count against that
  budget.
- **Bulk does not belong here.** For a recipient list use the campaign actions: Create Campaign, Add
  Campaign Recipients (it takes a list in one call), Start Campaign. One campaign node beats twenty
  send nodes, and it is the path the single-send warning above points to.

---

## Publish

Saving a node is not enough. Click **Publish** in the toolbar and confirm in the dialog. Until you do,
live traffic runs the previous version.

---

## Worked example (from the private test run)

Flow published and Live, two rows in the sheet, webhook POSTed once:

- Row 1 was addressed to the sending device's own number: the API returned message id
  `3EB0B282264CF06F65442A`, `chat_jid` equal to that number and `is_from_me: true`. It is the self-chat
  case described above, not a delivery to a customer.
- Row 2 went to a different number: the API returned message id `3EB0AD402896820D7019A9` and the
  message arrived in that chat.

Both sends came from the same run, which is the point of the blueprint: one trigger, one sheet read,
one send per row.

---

## Getting this flow to another user

ViaSocket does not document a JSON export or import. Two supported routes:

1. **Template**: in the flow list, open the workflow's ⋮ menu, choose Share, then Create Template. It
   is published on the ViaSocket Templates page with a URL you can share, and you can unpublish it
   later. A template carries the steps, app selections and app events, but **not** connected accounts,
   workflow data, or the values typed into fields. The user who opens it must pick their own
   connection, device, spreadsheet and values.
2. **Duplicate**: the same ⋮ menu has Duplicate, which copies the flow into the same or another
   workspace. Connections already present in the destination workspace carry over.

Because field values and connections are never carried over, this blueprint is still the fastest path
for a new user even when a template is published.

Sources: https://viasocket.com/help/workflow/managing-workflows-1/create-and-share-a-template
and the ViaSocket help page on duplicating workflows across workspaces.
