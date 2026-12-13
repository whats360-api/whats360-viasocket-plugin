#!/usr/bin/env python3
"""Render the Arabic RTL manual for the Whats360 ViaSocket plug.

Usage:  python3 guide/manual/build_manual.py
Output: guide/whats360-manual-ar.html  (+ .pdf via headless Chrome)

The content lives in content_ar.py as a list of chapters, each a list of blocks.
Block kinds: h2, h3, p, ul, ol, table, warn, note, shot, kv, code, pagebreak.
Nothing here is hand-edited HTML: the whole document is generated so that the
field-by-field structure can be extended without touching layout.
"""
import html
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import content_ar as C  # noqa: E402

CSS = """
@page { size: A4; margin: 16mm 14mm 18mm 14mm; }
* { box-sizing: border-box; }
body { font-family: "Noto Sans","Noto Naskh Arabic","DejaVu Sans",sans-serif;
       direction: rtl; text-align: right; color:#1c2b29; font-size: 11.2pt;
       line-height: 1.85; margin:0; }
h1 { font-size: 26pt; color:#0b6b60; margin:0 0 6mm 0; line-height:1.35; }
h2 { font-size: 16pt; color:#0b6b60; margin: 9mm 0 3mm 0; padding-bottom:2mm;
     border-bottom: 2px solid #d7e8e4; page-break-after: avoid; }
h3 { font-size: 12.6pt; color:#128C7E; margin: 6mm 0 2mm 0; page-break-after: avoid; }
h4 { font-size: 11.6pt; color:#0b6b60; margin: 4mm 0 1.5mm 0; page-break-after: avoid; }
p { margin: 0 0 2.6mm 0; }
ul, ol { margin: 0 0 3mm 0; padding-inline-start: 7mm; }
li { margin-bottom: 1.4mm; }
code { font-family: "DejaVu Sans Mono", monospace; font-size: 9.6pt;
       background:#f2f6f5; padding:0.4mm 1.4mm; border-radius:2px;
       direction: ltr; unicode-bidi: embed; }
table { width:100%; border-collapse: collapse; margin: 2mm 0 4mm 0; font-size: 10pt;
        page-break-inside: avoid; }
table.big { page-break-inside: auto; }
th { background:#f2f6f5; color:#0b6b60; text-align:right; font-weight:600;
     border:1px solid #d7e8e4; padding:2mm 2.4mm; }
td { border:1px solid #e2ecea; padding:1.8mm 2.4mm; vertical-align: top; }
.warn { background:#fff8e1; border-inline-start:4px solid #e0a800; padding:3mm 3.4mm;
        margin:0 0 4mm 0; page-break-inside: avoid; border-radius:3px; }
.note { background:#eef6f4; border-inline-start:4px solid #128C7E; padding:3mm 3.4mm;
        margin:0 0 4mm 0; page-break-inside: avoid; border-radius:3px; }
.shot { margin: 3mm 0 5mm 0; page-break-inside: avoid; }
.shot img { width:100%; border:1px solid #cfe0dc; border-radius:3px; }
.shot .cap { font-size:9.4pt; color:#4b5f5b; margin-top:1.6mm; text-align:center; }
.pending { background:#fdecea; border-inline-start:4px solid #c0392b; padding:2.4mm 3mm;
           margin:0 0 4mm 0; font-size:10pt; border-radius:3px; }
.cover { page-break-after: always; padding-top: 55mm; text-align:center; }
.cover .sub { font-size:14pt; color:#4b5f5b; margin-bottom:10mm; }
.cover .meta { font-size:10pt; color:#6b7f7b; line-height:2; }
.cover .rule { width:60mm; height:4px; background:#128C7E; margin:8mm auto; }
.cover .links { margin-top:9mm; font-size:10.5pt; color:#1c2b29; line-height:2.1; }
.cover .links .lbl { color:#4b5f5b; }
.cover .links a { color:#0b6b60; text-decoration:none; direction:ltr; unicode-bidi:embed; }
.toc { page-break-after: always; }
.toc ol { padding-inline-start: 6mm; }
.toc li { margin-bottom:1.2mm; font-size:11pt; }
.toc .lvl2 { font-size:10pt; color:#4b5f5b; margin-inline-start:5mm; }
.node { page-break-before: always; }
.pagebreak { page-break-after: always; }
.field { page-break-inside: avoid; }
.small { font-size:9.6pt; color:#4b5f5b; }
"""


def esc(t):
    return html.escape(str(t), quote=False)


def render_block(b, root):
    kind = b[0]
    if kind == "h2":
        return "<h2>%s</h2>" % esc(b[1])
    if kind == "h3":
        return "<h3>%s</h3>" % esc(b[1])
    if kind == "h4":
        return "<h4>%s</h4>" % esc(b[1])
    if kind == "p":
        return "<p>%s</p>" % esc(b[1])
    if kind == "ul":
        return "<ul>%s</ul>" % "".join("<li>%s</li>" % esc(i) for i in b[1])
    if kind == "ol":
        return "<ol>%s</ol>" % "".join("<li>%s</li>" % esc(i) for i in b[1])
    if kind == "warn":
        return '<div class="warn">%s</div>' % esc(b[1])
    if kind == "note":
        return '<div class="note">%s</div>' % esc(b[1])
    if kind == "pending":
        return '<div class="pending">%s</div>' % esc(b[1])
    if kind == "pagebreak":
        return '<div class="pagebreak"></div>'
    if kind == "code":
        return "<p><code>%s</code></p>" % esc(b[1])
    if kind == "table":
        head, rows = b[1], b[2]
        h = "".join("<th>%s</th>" % esc(c) for c in head)
        body = "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % esc(c) for c in r) for r in rows)
        cls = ' class="big"' if len(rows) > 12 else ""
        return "<table%s><thead><tr>%s</tr></thead><tbody>%s</tbody></table>" % (cls, h, body)
    if kind == "fieldref":
        import json as _json
        man = _json.load(open(os.path.join(ROOT, "manifest/whats360-manifest.json"),
                              encoding="utf-8"))
        parts = []
        for item in man["items"]:
            ins = [i for i in item.get("inputs", []) if i.get("type") != "help"]
            if not ins:
                continue
            ver = str(item.get("version", "?"))
            if ver.upper().startswith("V"):
                ver = ver[1:]
            parts.append("<h3>%s (%s) — V%s</h3>" % (
                esc(item.get("name") or item["key"]), esc(item["key"]), esc(ver)))
            rows = [[i.get("label") or "", i["key"],
                     "مطلوب" if i.get("required") else "اختياري",
                     i.get("type", "")] for i in ins]
            h = "".join("<th>%s</th>" % esc(c) for c in
                        ["الحقل كما يظهر في المحرر", "المفتاح", "إلزامي؟", "النوع"])
            b = "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % esc(c) for c in r)
                        for r in rows)
            parts.append("<table><thead><tr>%s</tr></thead><tbody>%s</tbody></table>" % (h, b))
        return "\n".join(parts)
    if kind == "matrix":
        import csv as _csv
        rows = list(_csv.DictReader(open(os.path.join(ROOT, "docs/reference/coverage-matrix.csv"),
                                         encoding="utf-8")))
        order, agg = [], {}
        for r in rows:
            k = r["node_key"]
            if k not in agg:
                agg[k] = {"name": r["node_name"], "fields": 0, "guide": 0, "repo": 0,
                          "plug": 0, "notes": 0, "explained": 0}
                order.append(k)
            a = agg[k]
            if r["gap_class"] == "help-note":
                a["notes"] += 1
                continue
            a["fields"] += 1
            a["guide"] += r["in_pdf_guide"] == "True"
            a["explained"] += r.get("in_guide_explained") == "True"
            a["repo"] += r["in_repo_pages"] == "True"
            a["plug"] += r["in_plug_page"] == "True"
        body = []
        tot = {"fields": 0, "guide": 0, "repo": 0, "plug": 0, "notes": 0, "explained": 0}
        for k in order:
            a = agg[k]
            for key in tot:
                tot[key] += a[key]
            body.append([a["name"] or k, str(a["fields"]), str(a["explained"]),
                         str(a["guide"]), str(a["repo"]), str(a["plug"])])
        body.append(["الإجمالي", str(tot["fields"]), str(tot["explained"]),
                     str(tot["guide"]), str(tot["repo"]), str(tot["plug"])])
        head = ["النود", "حقول إدخال", "شرح حقل بحقل", "مذكور في الدليل",
                "في صفحات المستودع", "في نص صفحة الإضافة"]
        h = "".join("<th>%s</th>" % esc(c) for c in head)
        b = "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % esc(c) for c in r) for r in body)
        return ("<table><thead><tr>%s</tr></thead><tbody>%s</tbody></table>"
                % (h, b))
    if kind == "shot":
        path, cap = b[1], b[2]
        full = os.path.join(ROOT, path)
        rel = os.path.relpath(full, os.path.join(ROOT, "guide"))
        if not os.path.exists(full):
            return '<div class="pending">صورة مؤجلة: %s (الملف غير موجود بعد)</div>' % esc(path)
        return ('<div class="shot"><img src="%s"/><div class="cap">%s</div></div>'
                % (esc(rel), esc(cap)))
    raise ValueError("unknown block %r" % (kind,))


def build():
    out = []
    out.append("<!doctype html><html lang='ar' dir='rtl'><head><meta charset='utf-8'>")
    out.append("<title>%s</title><style>%s</style></head><body>" % (esc(C.TITLE), CSS))
    out.append('<div class="cover"><h1>%s</h1><div class="rule"></div>'
               '<div class="sub">%s</div><div class="meta">%s</div>'
               % (esc(C.TITLE), esc(C.SUBTITLE), "<br/>".join(esc(m) for m in C.COVER_META)))
    out.append('<div class="links">'
               '<div><span class="lbl">الإضافة على ViaSocket: </span>'
               '<a href="https://viasocket.com/integrations/whats360">'
               'https://viasocket.com/integrations/whats360</a></div>'
               '<div><span class="lbl">المستودع على GitHub: </span>'
               '<a href="https://github.com/whats360-api/whats360-viasocket-plugin">'
               'https://github.com/whats360-api/whats360-viasocket-plugin</a></div>'
               '</div></div>')
    # table of contents
    out.append('<div class="toc"><h2>الفهرس</h2><ol>')
    for ch in C.CHAPTERS:
        out.append("<li>%s</li>" % esc(ch["title"]))
        for sub in ch.get("toc", []):
            out.append('<div class="lvl2">%s</div>' % esc(sub))
    out.append("</ol></div>")
    for ch in C.CHAPTERS:
        cls = ' class="node"' if ch.get("newpage") else ""
        out.append("<section%s>" % cls)
        out.append("<h2>%s</h2>" % esc(ch["title"]))
        for b in ch["blocks"]:
            out.append(render_block(b, ROOT))
        out.append("</section>")
    out.append("</body></html>")
    # plain-text digest of the chapters that explain fields, used by build_matrix.py
    # so that the appendix listings cannot count as field-by-field documentation.
    digest = []
    for ch in C.CHAPTERS:
        if ch.get("appendix"):
            continue
        digest.append(ch["title"])
        for b in ch["blocks"]:
            if b[0] in ("h2", "h3", "h4", "p", "warn", "note"):
                digest.append(str(b[1]))
            elif b[0] in ("ul", "ol"):
                digest.extend(str(x) for x in b[1])
            elif b[0] == "table":
                for row in b[2]:
                    digest.append(" | ".join(str(c) for c in row))
    with open(os.path.join(HERE, "guide-body-text.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(digest))
    html_out = "\n".join(out)
    path = os.path.join(ROOT, "guide", "whats360-manual-ar.html")
    with open(path, "w", encoding="utf-8") as f:
        f.write(html_out)
    pdf = path[:-5] + ".pdf"
    subprocess.run(["google-chrome", "--headless", "--disable-gpu", "--no-sandbox",
                    "--no-pdf-header-footer", "--print-to-pdf=" + pdf,
                    "file://" + path], check=True, capture_output=True)
    n = pdf_pages(pdf)
    print("html: %s (%d KB)" % (path, len(html_out) // 1024))
    print("pdf : %s (%d pages)" % (pdf, n))
    return n


def pdf_pages(pdf):
    try:
        data = open(pdf, "rb").read()
        return data.count(b"/Type /Page") - data.count(b"/Type /Pages")
    except Exception:
        return -1


if __name__ == "__main__":
    build()
