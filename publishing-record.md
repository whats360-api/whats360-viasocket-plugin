# Publishing record — Whats360 — WhatsApp API

- **app_name**: Whats360 — WhatsApp API
- **app_id**: rowytqjdijwn
- **slug**: whats360
- **marketplace_url**: https://viasocket.com/integrations/whats360
- **org_id**: 20642
- **status**: published
- **audience**: Public
- **published_at_utc**: 2026-12-10T22:42:00Z
- **definition_updated_at**: 2026-12-10T22:43:20.000Z
- **connection_type**: Basic
- **preferred_auth_version**: rowr6gf7jpc4
- **actions_count**: 21
- **triggers_count**: 4
- **categories**: Communication / Marketing / Notifications / Commerce
- **tags_count**: 33
- **description_chars**: 1304
- **icon_url**: https://affiegy.com/wp-content/uploads/2026/12/whats360-icon-512-b06d5966.png
- **brand_color**: #25D366
- **domain**: whats360.live
- **support_whatsapp**: +201030741766
- **support_link**: https://wa.me/201030741766
- **audit_verdict**: APPROVED WITH LIMITATIONS
- **manifest_sha256**: 37551c3d259c6fae93c454af231e599c422e8dd6905e9104411f8b7915b1ad51
- **actions**: Send Text Message | Send Image | Send Video | Send Audio | Send Document | List Devices | Get Device Status | Get Device QR Code | List Campaigns | Get Campaign Status | Create Campaign | Add Campaign Recipients | Start Campaign | Pause Campaign | Resume Campaign | Stop Campaign | Delete Campaign | Create Device | Connect Device | Disconnect Device | Delete Device
- **triggers**: New Incoming Message | Outgoing Message Sent | Message Send Failed | Subscription Ending
- **limitations**: No reply-to-message support (closed Whats360 API); webhooks unsigned (use body.message.id as duplicate guard); unknown instance_id can fall back to another device on the same token; Message Send Failed and Subscription Ending triggers not fired in testing.
- **evidence**: Real sends with ids 3EB09443D57DBBBADAF5CB, 3EB099013D90316077272C, 3EB07B3B69EF58499E4805, 3EB062B4ED4CC6DB302205, 3EB090863E9CF2E6C8641C, 3EB03522AEE0326EC008DF, all reconciled in the Whats360 dashboard inbox; campaign and device lifecycles run on throwaway objects and deleted.

Generated from the live app definition. Companion files: manifest/whats360-manifest.json, docs/audit/whats360-audit-report.md, guide/whats360-guide.pdf.
