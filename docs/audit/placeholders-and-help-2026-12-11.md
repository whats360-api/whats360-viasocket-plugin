# Identifier cleanup and help text — 2026-12-11

Two surfaces were audited and completed in one pass: the public repository at HEAD and the
published Whats360 app in ViaSocket. Everything below was read back after the change, not assumed.

## 1) What was wrong

| Where | Finding |
|---|---|
| `guide/whats360-guide.pdf`, `guide/whats360-guide.html` (old copies) | Contained a forbidden number (`2011…57224`) and a real LID, and were generated from a 21-action / 4-trigger manifest: stale, and missing the single-send warning. |
| Action and node pages, `manifest/whats360-manifest.json` | Used the support line `201030741766` as a customer's example recipient, so the number appeared outside the "official support" label rule 1 requires. |
| `docs/viasocket-flow-guide-ar.md`, `docs/audit/whats360-audit-report.md` | Carried the account's device id `whats360user` and the support number as a bare test target. |
| `docs/actions/send_audio.md` | Said the Caption field substitutes `{name}` and `{phone}` on a page that also says audio has no caption field. |
| App, New Incoming Message | The published sample data carried a real LID as `sender_jid`; the setup guide carried the account's device id as an example. |
| App, Send Image / Video / Audio / Document | The Recipient field help did not start with the single-send warning (Send Text Message had it). |
| App, Send Text Message | The description carried the warning twice. |

## 2) What changed in the repository

- Example recipients are now `201234567890` (a placeholder) everywhere the support line was standing in
  as a customer's number. The support line itself keeps its label where it is meant as support:
  `docs/reference/build-decisions.md` rule 1, `publishing-record.*`, and the guide's support row.
- The device id is gone from the flow guide and the audit report.
- `docs/actions/send_audio.md` now says audio has no message or caption field, so no `{name}`/`{phone}`
  substitution happens there.
- `manifest/whats360-manifest.json` was refreshed from the live app for the six items this pass
  touched (Send Text Message V9, Send Image V10, Send Video V10, Send Audio V7, Send Document V10,
  New Incoming Message V7): description, every input's label, help, placeholder and required flag.
- Both guides were regenerated from that manifest and re-rendered to PDF. They carry the warning at
  the top, how sending works, the campaign defaults, every action and trigger with each field's help,
  and the known limits. Neither contains a real number, LID, jid or device id.

## 3) What changed in the app (published, public)

| Item | Version | Change |
|---|---|---|
| Send Image | V10 | Recipient help now opens with the warning |
| Send Video | V10 | same |
| Send Audio | V7 | same |
| Send Document | V10 | same |
| New Incoming Message | V6 | sample data: the real LID replaced with `123456789012345@lid` |
| New Incoming Message | V7 | setup guide: the example device id replaced with `ab12cd34ef56` |
| Send Text Message | V9 (row only) | description: the duplicated warning removed |

Publishes were made with the dry run skipped (a Basic connection), so the versions stay
`NOT_VERIFIED` until viaSocket's own review runs them. No test send was made.

## 4) Still open

- `Get Device Status` still names the account's device id in its description, in the app and in the
  manifest. It is outside the six items this pass was allowed to publish; it needs its own publish.
- The remaining generated pages under `docs/actions/` and `docs/triggers/` still show the field help
  as it read on 2026-12-11 morning for the items not refreshed here. Their facts, warnings and limits
  are current; only the per-field help column lags the app.
- The single-send refusal and the typed confirmation phrase «أتحمل المسؤولية» stay designed and
  unbuilt, by the owner's decision.
