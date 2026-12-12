# The node panel that blanks on Save

Written 2026-12-12. Replaces the earlier warning-only note about the ViaSocket node panel. The cause below is proven, not inferred: it was reproduced, fixed, and read back through the API.

## The symptom

Open a Whats360 node in a flow, the values are there, press Save, and some come back empty. The worst case is the Device field: it renders as Select device and Save writes that blank over a working device id, leaving the node unable to send.

## The cause

A node is pinned to an action version. When the action has published a newer version than the node pinned one, the panel renders the field set of the pinned version and shows the banner New version of this action is available - Update.

Pressing Update moves the node to the new version and the panel re-renders. In that re-render the Device dropdown comes back empty (Select device) even though the connection is still set. Pressing Save in that state persists the empty device.

On 2026-12-12 the Chatbot node in scriACRahzgb was pinned to row9kbf61fsb (16 fields) while the action carried 18. After Update to V13 the Device field read Select device; Save in that state would have written a blank device.

A second, related trap: the panel renders only the fields it knows how to draw. With this action that is instance_id, jid, incoming_message and keyword_replies; fields such as is_group, reply_type, quote, contact_phone and is_from_me have no input at all. A guard that depends on one of those fields receives nothing unless the code falls back to context.req.body.message itself.

## The rule that prevents it

After any version Update, or any change of connection, re-pick the Device before pressing Save. Then read the node back through the API and confirm used_variables.plugin.<Node>.instance_id holds the device id, not an empty string.

Guard code must not depend on a field the panel cannot render: read context.req.body.message, using the mapped field only as a first choice.

## The test that proves it

1. Open the node, read the values on screen.
2. Press Save.
3. Read the node back: GET https://flow-api.viasocket.com/projects/proj20642/scripts/<flowId>?type=flow and check used_variables.plugin.<Node>.

Passing result, 2026-12-12, after re-picking the device:

- Chatbot node: actionVersionId rowr9vlfvfyq, instance_id ab12cd34ef56, jid from body.message.chat_jid, keyword_replies 722 characters.
- Group Sender node: actionVersionId rowf1o939i2e, instance_id ab12cd34ef56, jid 120363000000000000@g.us, keyword_replies 571 characters, 27 used_variables keys.

Nothing blanked in either case. A node that still blanks after this sequence is a different bug and must not be published.

## Publishing an action version (runbook, previously undocumented)

Publishing is not a share endpoint and there is no publish route. It is two updates:

    PUT https://flow-api.viasocket.com/developers/20642/update/actions?identifier=<actionId>&filter=updateActionDetails
    body: {"status":"published","actionversionrecordid":"<version rowid>"}

    PUT https://flow-api.viasocket.com/developers/20642/update/action_version?identifier=<version rowid>&filter=updateActionVersionDetails
    body: {"status":"published"}

Headers on both: content-type: application/json, x-dh-agent-via: chatbot, x-dh-agent-skill: viasocket-developer-hub-action.

The version rowid is the rowid field of the version row, not the V12 style label; passing the label fails with unable to update entry for actions. Read back getAllActions and confirm actionversionrecordid points at the new rowid, and the Developer Hub chip reads Shared V<n>.

Writing an action version itself is one call:

    PUT https://flow-api.viasocket.com/developers/20642/agent/plugs/rowytqjdijwn/actions
    body: {key, name, type, description (non-empty), inputFields: [...], code: {perform: "<code>"}}

identifier, plugin_id, perform, inputjson and publish are rejected as body keys.

## Row creation gotcha

The webhook create form event tiles are a multi-select and the default is the outgoing tile. Clear it before choosing incoming, or the row carries both and re-creates the loop. The receive-mode tab (استقبال بيانات) is a different feature: it gives a whats360 inbound URL, it does not feed a flow.
