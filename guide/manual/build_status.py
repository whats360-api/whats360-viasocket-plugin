#!/usr/bin/env python3
"""Build docs/reference/node-status.csv: one row per manifest node, with its state.

States
  Tested           we ran it end to end and have evidence (a flow run, a screenshot of the result)
  Documented only  it exists and is documented from the manifest and the live panel, never run by us
  Missing          no page, no fields, or not in the manifest
"""
import csv
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

TESTED = {
    "send_text_message": "شغلناه فعليا في فلوهات الإرسال الخمسة، والرسالة وصلت على واتساب",
    "send_image": "اتجرب في نفس سلسلة الإرسال، والصورة وصلت",
    "send_video": "اتجرب في نفس سلسلة الإرسال، والفيديو وصل",
    "send_audio": "اتجرب في نفس سلسلة الإرسال، والصوت وصل",
    "send_document": "اتجرب في نفس سلسلة الإرسال، والمستند وصل",
    "match_numbered_reply": "الشات بوت (V19 في المحرر) اتجرب برد على رسالة واردة، والرد رجع صح",
    "whats360_group_sender": "Group Sender (V24 في المحرر) اتجرب على جروب حقيقي، والرسالة وصلت للجروب",
    "new_incoming_message": "اتجرب ضمن تجربة الشات بوت: الرد كان بيبدأ من رسالة واردة فعلا",
}

SHOTS = {
    "list_devices": "guide/shots/panel-list-devices.png",
    "get_device_status": "guide/shots/panel-get-device-status.png",
    "get_device_qr": "guide/shots/panel-get-device-qr.png",
    "list_campaigns": "guide/shots/panel-list-campaigns.png",
    "get_campaign_status": "guide/shots/panel-get-campaign-status.png",
    "create_campaign": "guide/shots/panel-create-campaign.png",
    "add_campaign_recipients": "guide/shots/panel-add-recipients.png",
    "start_campaign": "guide/shots/panel-start-campaign.png",
    "pause_campaign": "guide/shots/panel-pause-campaign.png",
    "resume_campaign": "guide/shots/panel-resume-campaign.png",
    "stop_campaign": "guide/shots/panel-stop-campaign.png",
    "delete_campaign": "guide/shots/panel-delete-campaign.png",
    "create_device": "guide/shots/panel-create-device.png",
    "connect_device": "guide/shots/panel-connect-device.png",
    "disconnect_device": "guide/shots/panel-disconnect-device.png",
    "delete_device": "guide/shots/panel-delete-device.png",
    "outgoing_message_sent": "guide/shots/panel-trigger-outgoing-sent.png",
    "message_send_failed": "guide/shots/panel-trigger-send-failed.png",
    "subscription_ending": "guide/shots/panel-trigger-subscription-ending.png",
}

NAMES = {
    "list_devices": "List Devices", "get_device_status": "Get Device Status",
    "get_device_qr": "Get Device QR Code", "list_campaigns": "List Campaigns",
    "get_campaign_status": "Get Campaign Status", "create_campaign": "Create Campaign",
    "add_campaign_recipients": "Add Campaign Recipients", "start_campaign": "Start Campaign",
    "pause_campaign": "Pause Campaign", "resume_campaign": "Resume Campaign",
    "stop_campaign": "Stop Campaign", "delete_campaign": "Delete Campaign",
    "create_device": "Create Device", "connect_device": "Connect Device",
    "disconnect_device": "Disconnect Device", "delete_device": "Delete Device",
    "outgoing_message_sent": "Outgoing Message Sent", "message_send_failed": "Message Send Failed",
    "subscription_ending": "Subscription Ending",
}


def rows():
    m = json.load(open(os.path.join(ROOT, "manifest/whats360-manifest.json")))
    out = []
    for n in m["items"]:
        k = n["key"]
        kind = n.get("kind", "")
        name = NAMES.get(k) or k.replace("_", " ").title()
        if k in TESTED:
            state, ev = "Tested", TESTED[k]
        else:
            state = "Documented only"
            ev = "مبني ومنشور وموثق من الـ manifest واللوحة، ومجرّبناهوش بنفسنا"
        out.append({"node_key": k, "node_name": name, "type": kind,
                    "version": n.get("version", ""), "inputs": len(n.get("inputs") or []),
                    "state": state, "evidence": ev, "screenshot": SHOTS.get(k, "")})
    # a node that exists in the builder but not in the manifest
    out.append({"node_key": "whats360_order_alert", "node_name": "Whats360 Order Alert",
                "type": "action", "version": "", "inputs": "", "state": "Missing",
                "evidence": "موجود في المحرر وموثق في الدليل، لكنه مش موجود في الـ manifest ولا ليه صفحة في الريبو. "
                            "اتجرب جزئيا بس (تنبيه واحد)",
                "screenshot": "guide/shots/order-alert-fields.png"})
    return out


def main():
    rs = rows()
    path = os.path.join(ROOT, "docs/reference/node-status.csv")
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rs[0].keys()))
        w.writeheader()
        w.writerows(rs)
    from collections import Counter
    c = Counter(r["state"] for r in rs)
    print(path, len(rs), dict(c))


if __name__ == "__main__":
    main()
