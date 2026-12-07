"""Extract every unsolved Le Figaro ad (date, reference, ciphertext) into corpus.json.

python -I extract_corpus.py <Ciphers repo root>
Reads the .md files only; executes nothing from the repo."""
import json
import os
import re
import sys

root = sys.argv[1]
folder = os.path.join(root, "Le Figaro Unsolved")
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "corpus.json")


def parse(path):
    text = open(path, encoding="utf-8").read()
    title = re.search(r"^# (.+?) — (.+)$", text, re.M)
    ct = re.search(r"\*\*Ciphertext\*\*\s*\n(.*?)(?:\n---|\n## |\Z)", text, re.S)
    extra = text[ct.end():].strip() if ct else ""
    return {
        "date": title.group(1).strip() if title else None,
        "ref": title.group(2).strip() if title else None,
        "ct": ct.group(1).strip() if ct else None,
        "extra": extra,
    }


rows = []
for name in sorted(os.listdir(folder)):
    if not name.endswith(".md") or name == "README.md":
        continue
    row = parse(os.path.join(folder, name))
    row["file"] = name
    m = re.match(r"(\d{4})(\d{2})(\d{2})", row["ref"] or "")
    row["ymd"] = m.group(0) if m else ""
    rows.append(row)

rows.sort(key=lambda r: (r["ymd"], r["ref"]))
json.dump(rows, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(rows), "ads;", sum(1 for r in rows if not r["ct"]), "without ciphertext;",
      sum(1 for r in rows if r["extra"]), "with extra text after the ciphertext")
