#!/usr/bin/env python3
"""Render the bilingual guide from the manifest.

Usage:  python3 guide/build_guide.py
Output: guide/whats360-guide.html and guide/whats360-guide-final.html
        (both carry every item in manifest/whats360-manifest.json)

The prose sections (how sending works, campaigns, the incoming trigger, known
limitations) stay as they are in the current files: this script replaces only
the Actions and Triggers lists, so a regenerated guide can never disagree with
the manifest about which nodes exist or how many there are.
"""
import html
import json
import os
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "manifest" / "whats360-manifest.json"
FILES = [ROOT / "guide" / "whats360-guide.html", ROOT / "guide" / "whats360-guide-final.html"]

WARN_AR = ("⚠️ إرسال فردي: رقم واحد ورسالة واحدة. ممنوع تستخدمها لقايمة مستلمين، "
           "لأنها بتبعت ورا بعضها من غير فواصل. للإرسال الجماعي استخدم نود الحملات.")
WARN_EN = ("Single send only: one recipient, one message. Do not use with a recipient list, "
           "sends fire back to back with no spacing. Use the campaign action for bulk sends.")

SEND_KEYS = {"send_text_message", "send_image", "send_video", "send_audio", "send_document",
             "new_incoming_message"}


def esc(text):
    return html.escape(str(text), quote=True)


def desc_html(text):
    return esc(text).replace("\n\n", "<br><br>").replace("\n", " ")


def fields_table(item):
    rows = []
    for f in item.get("inputs") or []:
        typ = esc(f.get("type") or "")
        if f.get("required"):
            typ += " <strong>(required)</strong>"
        help_ = esc(f.get("help") or "")
        ph = f.get("placeholder") or f.get("default")
        if ph and str(ph).strip() and str(ph) not in ("Select device", "Select type", "Select template"):
            help_ += "<br><code>" + esc(ph) + "</code>"
        rows.append(
            "<tr><td><code>%s</code></td><td>%s</td><td>%s</td><td>%s</td></tr>"
            % (esc(f.get("key")), esc(f.get("label")), typ, help_)
        )
    if not rows:
        return ""
    return ("<table><thead><tr><th>key</th><th>label</th><th>type</th><th>help</th></tr></thead>"
            "<tbody>" + "".join(rows) + "</tbody></table>")


def item_html(item, kind):
    key = item.get("key", "")
    name = item.get("name", key)
    version = item.get("version") or ""
    head = "<h3 id=\"%s\">%s <small>(%s, <code>%s</code>, %s)</small></h3>" % (
        esc(key), esc(name), kind, esc(key), esc(version))
    body = ""
    if key in SEND_KEYS:
        body += "<div class=\"desc\"><strong>%s</strong><br><strong>%s</strong><br><br>" % (
            esc(WARN_AR), esc(WARN_EN))
    else:
        body += "<div class=\"desc\">"
    body += desc_html(item.get("description") or "") + "</div>"
    return "<section class=\"item\">" + head + body + fields_table(item) + "</section>\n"


def build(path, manifest):
    items = manifest["items"]
    actions = [i for i in items if i.get("type") == "action"]
    triggers = [i for i in items if i.get("type") == "trigger"]

    text = path.read_text(encoding="utf-8")
    start = text.index("<h2>Actions (")
    end = text.index("<h2>حدود معروفة")
    prefix, tail = text[:start], text[end:]

    prefix = re.sub(r"audience Public · \d+ actions · \d+ triggers",
                    "audience Public · %d actions · %d triggers" % (len(actions), len(triggers)), prefix)
    prefix = prefix.replace(
        "<tr><td><strong>Support</strong></td><td>https://whats360.live/user/tickets</td></tr>",
        "<tr><td><strong>Support</strong></td><td>https://whats360.live/user/tickets · "
        "WhatsApp +201030741766 (Whats360 official support)</td></tr>")
    prefix = re.sub(r"<tr><td><strong>Generated</strong></td><td>[^<]*</td></tr>",
                    "<tr><td><strong>Generated</strong></td><td>2026-12-11 export of the live app, "
                    "regenerated 2026-12-12 from the manifest</td></tr>", prefix)
    note = ("<p style='margin:10px 0 0;font-size:8.8pt;color:#0b6b60'><strong>"
            "الدليل العربي (guide/whats360-manual-ar.html) هو المرجع الكامل، وده ملخّص مولّد من المانيفست."
            "</strong> / This guide is generated from the manifest; the Arabic manual is the complete reference."
            "</p>\n")
    if "المرجع الكامل" not in prefix:
        anchor = prefix.index("<h2>")
        prefix = prefix[:anchor] + note + prefix[anchor:]

    generated = ["<h2>Actions (%d)</h2>\n" % len(actions)]
    generated += [item_html(i, "action") for i in actions]
    generated.append("<h2>Triggers (%d)</h2>\n" % len(triggers))
    generated += [item_html(i, "trigger") for i in triggers]

    path.write_text(prefix + "".join(generated) + tail, encoding="utf-8")
    return len(actions), len(triggers)


def main():
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    for f in FILES:
        a, t = build(f, manifest)
        print("%s: %d actions, %d triggers, %d bytes" % (f.name, a, t, f.stat().st_size))


if __name__ == "__main__":
    main()
