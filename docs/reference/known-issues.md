# Known issues

This is the first page to read when something in the Whats360 plug fails. It collects the failures that keep coming back, what each one looks like, why it happens, and the fix that worked. Deeper detail lives in the linked pages.

Related pages: [node-save-bug.md](node-save-bug.md) for the save failures in detail, [loop-guard.md](loop-guard.md) for the two-flow loop.

## A node returns 400 "Keyword rules could not be read"

**What you see:** the node fails with status 400 and a message that names a line whose reply type is unknown, for example: Keyword rules could not be read: line 1 has an unknown reply type "...". Each line is: keyword | mode | reply.

**Cause:** typing multi-line rules character by character in the builder field stores each newline as the two characters backslash and n. Several rules then collapse into one line and the parser rejects the whole set.

**Fix:**
1. Clear the field and enter the rules one line at a time, pressing the real Enter key between lines, or paste the text so the line breaks are real.
2. Do not paste through a script that wraps each line in quotes; that puts literal quote characters in the field.
3. Before saving, check the field's value: zero literal backslash-n sequences and the expected number of real line breaks.
4. Blur the field, wait for the unsaved-changes marker, then Save.

**Verify:** reload, reopen the node, and check the same two counts; then send one word and confirm the run returns a message id rather than a 400.

## A node's settings do not save, or Save does nothing

**What you see:** you type into a field, click Save, and nothing happens. Save looks disabled or the page just sits there. After a reload the old value is back.

**Cause:** the node panel only marks the form as changed when the field loses focus. Until you click somewhere else, Save stays disabled and the panel does not register the edit at all. On the Group Sender node the field is a mentions widget, and it does not take focus unless you click inside it with the mouse.

**Fix:**
1. Open the node. If clicking its label on the canvas does nothing, open it from the steps list, or open the flow URL with the step id on the end.
2. Click inside the field with the mouse, not just tab into it.
3. Select all and replace the text.
4. Click on another field so this one loses focus. The panel should now show unsaved changes and enable Save.
5. Click Save and wait for the marker to clear.
6. Reload the page fully, open the node again, and check the value.

**Verify:** the value after a full reload matches what you typed, character for character.

## Settings come back blank after a version Update

**What you see:** you update the node to the current action version, and the Device field reads "Select device" instead of the device it had.

**Cause:** a version Update re-renders the device field and clears the selection, even though the stored value is unchanged.

**Fix:**
1. After the Update, re-pick the device from the list even though it looks filled.
2. Fill any other field you were editing.
3. Save, then reload and confirm the device id is still there.

**Verify:** the device field shows the device id after a reload, and a test run reaches that device.

## A flow refuses to save its node settings at all

**What you see:** every attempt to save on one flow fails, while the same edit saves on another flow.

**Cause:** the flow's stored step is in a state the editor will not rewrite.

**Fix:**
1. Duplicate a flow that does save.
2. Make the edit inside the copy first and confirm it stores.
3. Apply the same edit on the live flow. If the live flow still refuses, publish from the copy and repoint the webhook row to it.

**Verify:** read the value back in the flow you intend to keep live, then send one test message and confirm the reply.

## A node is pinned to an older action version

**What you see:** the node behaves like an older build of the action: missing fields, missing guards, old text.

**Cause:** the node keeps the action version it was created with until it is updated.

**Fix:**
1. Open the node and click Update if it is offered.
2. Re-pick the device.
3. Save and reload.

**Verify:** the node panel shows the fields of the current version and the value you expect.

## The two flows reply to each other in a loop

**What you see:** a message on one device triggers a reply from the other, which triggers a reply back, and it does not stop.

**Cause:** each flow's outgoing message arrives at the other flow as an incoming message, and nothing stops the chain.

**Fix:**
1. Set both webhook rows to incoming messages only, so a flow is never triggered by its own sends.
2. Keep the self-guard in the actions: drop messages where the sender is the account itself, and drop messages whose source is the API send path.
3. Keep the quote toggle on so the reply quotes the message it answers.

**Verify:** send one message and watch for a single reply, with no follow-up from the other flow for a few minutes.

## A media file arrives as BIN

**What you see:** the file arrives in WhatsApp as a document called BIN, instead of a playable audio, image or video.

**Cause:** the action sends no filename and no mime type, so the only type signal is the Content-Type the host serves. raw.githubusercontent serves pdf and mp4 as application/octet-stream.

**Fix:**
1. Host the file where it is served with the right Content-Type.
2. Use the jsDelivr form of the same repo path, which serves pdf as application/pdf, jpg as image/jpeg, mp3 as audio/mpeg and mp4 as video/mp4.
3. Send one test and check the message renders as media.

**Verify:** the received message shows the media player or image, not a document.

## The webhook row points at the wrong flow

**What you see:** a test message triggers a flow you did not expect, or two flows answer the same message.

**Cause:** two flows share a name, and the row was pointed at the wrong one.

**Fix:**
1. Open the webhook row and read the flow id it points at, not the flow name.
2. Compare it with the id in the flow's own URL.
3. Repoint the row to the intended flow id.
4. Disable the row that should not fire.

**Verify:** send one test message and confirm only the intended flow runs.
