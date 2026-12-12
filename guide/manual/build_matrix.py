#!/usr/bin/env python3
"""Build docs/reference/coverage-matrix.csv from the manifest and the repo.

One row per manifest field. Columns:
  node_key, node_name, field_key, field_type, label, required,
  in_pdf_guide, in_repo_pages, in_plug_page, gap_class, repo_files

gap_class is the named gap:
  ok                  documented in the guide, the repo pages and the plug page text
  help-note           a help/Note pseudo-field, not a user input (not a documentation gap)
  plug-page-pending   documented in guide and repo, missing from the plug page text
  missing-in-repo     documented in the guide, missing from the repo pages
  missing-everywhere  the guide does not cover it either
"""
import csv
import glob
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def read_all(patterns):
    text = {}
    for pat in patterns:
        for p in glob.glob(os.path.join(ROOT, pat), recursive=True):
            with open(p, encoding="utf-8", errors="ignore") as f:
                text[os.path.relpath(p, ROOT)] = f.read()
    return text


def main():
    manifest = json.load(open(os.path.join(ROOT, "manifest/whats360-manifest.json")))
    docs = read_all(["docs/**/*.md", "*.md"])
    docs = {k: v for k, v in docs.items() if "coverage-matrix" not in k}
    guide = read_all(["guide/*.html"])
    guide_text = "\n".join(guide.values())
    # chapters that explain fields one by one, appendix listings excluded
    body_path = os.path.join(ROOT, "guide/manual/guide-body-text.txt")
    explained_text = open(body_path, encoding="utf-8").read() if os.path.exists(body_path) else ""
    plug_text = "\n".join(v for k, v in docs.items()
                          if "plug-page" in k or "publishing-record" in k or k == "README.md")

    rows = []
    all_docs = "".join(docs.values())
    for item in manifest["items"]:
        if not item.get("inputs"):
            name = item.get("name") or item["key"]
            pat = re.compile(re.escape(name), re.I)
            rows.append([item["key"], name, "(no_inputs)", "none", "لا حقول إدخال", False,
                         bool(pat.search(guide_text)), bool(pat.search(explained_text)),
                         bool(pat.search(all_docs)), bool(pat.search(plug_text)),
                         "no-input", ""])
            continue
        for inp in item.get("inputs", []):
            fk = inp.get("key", "")
            label = inp.get("label") or ""
            ftype = inp.get("type", "")
            head = label.split("/")[0].strip()
            # A field counts as documented when its manifest key, or its label as the
            # builder shows it (two words or more, so generic one-word labels do not
            # match everywhere), appears in the page text.
            alts = [r"\b" + re.escape(fk) + r"\b"]
            for part in [x.strip() for x in label.split("/")]:
                # multi-word labels are distinctive; single-word ones only when long
                # enough not to be a stopword-like match ("Device", "Message", "Options").
                if len(part.split()) >= 2 or len(part) >= 5:
                    alts.append(re.escape(part))
            pat = re.compile("|".join(alts), re.I)
            in_repo = [p for p, t in docs.items() if pat.search(t)]
            in_guide = bool(pat.search(guide_text))
            explained = bool(pat.search(explained_text))
            in_plug = bool(pat.search(plug_text))
            if ftype == "help":
                cls = "help-note"
            elif not in_guide:
                cls = "missing-everywhere"
            elif not in_repo:
                cls = "missing-in-repo"
            elif not in_plug:
                cls = "plug-page-pending"
            else:
                cls = "ok"
            rows.append([item["key"], item.get("name", ""), fk, ftype, label,
                         inp.get("required", False), in_guide, explained, bool(in_repo),
                         in_plug, cls, ",".join(sorted(in_repo))[:120]])

    out = os.path.join(ROOT, "docs/reference/coverage-matrix.csv")
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["node_key", "node_name", "field_key", "field_type", "label",
                    "required", "in_pdf_guide", "in_guide_explained", "in_repo_pages",
                    "in_plug_page", "gap_class", "repo_files"])
        w.writerows(rows)

    from collections import Counter
    counts = Counter(r[10] for r in rows)
    print("fields:", len(rows))
    for k, v in counts.most_common():
        print("  %-20s %d" % (k, v))
    real = [r for r in rows if r[10] not in ("help-note", "no-input")]
    print("real input fields:", len(real))
    print("gaps that are not plug-page-pending:",
          [r[2] for r in real if r[10] not in ("ok", "plug-page-pending")])
    print("explained field by field in the guide:", sum(1 for r in real if r[7]), "/", len(real))


if __name__ == "__main__":
    main()
