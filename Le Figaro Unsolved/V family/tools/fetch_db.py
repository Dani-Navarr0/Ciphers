"""Fetch the decrypted ads of Didier Müller's Le Figaro database (apprendre-en-ligne.net), one POST per year,
and parse them into decrypted.json: [{date, ref, img, text, credit, comment, year}].

python -I fetch_db.py [first_year] [last_year]     (sequential, 3 s pause between requests)"""
import html
import json
import os
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://apprendre-en-ligne.net/crypto/Figaro/annonces.php"
first = int(sys.argv[1]) if len(sys.argv) > 1 else 1875
last = int(sys.argv[2]) if len(sys.argv) > 2 else 1900

ROW = re.compile(r"<b>([^<]*?\d{1,2}\.\d{1,2}\.\d{4})</B><BR><a href=([^ >]+\.jpg)[^>]*>.*?</td><td width=40%>(.*?)</td>",
                 re.S | re.I)


def clean(fragment):
    t = re.sub(r"<br\s*/?>", "\n", fragment, flags=re.I)
    t = re.sub(r"<[^>]+>", "", t)
    return html.unescape(t).strip()


def parse(page, year):
    out = []
    for date, img, cell in ROW.findall(page):
        m = re.search(r"<i>(.*?)</i>", cell, re.S)
        comment = clean(m.group(1)) if m else ""
        body = clean(re.sub(r"<i>.*?</i>", "", cell, flags=re.S))
        credit = ""
        c = re.search(r"\(([a-z/]+)\)\s*$", body)
        if c:
            credit = c.group(1)
            body = body[:c.start()].strip()
        ref = os.path.splitext(os.path.basename(img))[0]
        out.append({"date": date.strip(), "ref": ref, "img": img, "text": body, "credit": credit,
                    "comment": comment, "year": year})
    return out


allrows = []
path_json = os.path.join(HERE, "decrypted.json")
if os.path.exists(path_json):
    allrows = [r for r in json.load(open(path_json, encoding="utf-8")) if not first <= r["year"] <= last]
for year in range(first, last + 1):
    raw = os.path.join(HERE, f"y{year}_decrypted.html")
    if not os.path.exists(raw):
        data = f"jour=0&mois=0&annee={year}&auteur=0&auteur2=0&systeme=0&break=1&decrypt=1&table=1&Valider=Afficher"
        subprocess.run(["curl", "-s", "-m", "180", "-A", "Mozilla/5.0 (research script)", "-X", "POST", URL,
                        "--data", data, "-o", raw], check=True)
        time.sleep(3)
    page = open(raw, "rb").read().decode("latin-1")
    rows = parse(page, year)
    print(year, len(rows), "decrypted ads")
    allrows += rows
allrows.sort(key=lambda r: (r["year"], r["ref"]))
json.dump(allrows, open(path_json, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("total", len(allrows))
