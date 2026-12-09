"""The P series (24 June - 29 July 1896, headed P, signed C.): extract the 20 ads (incl. 18960707-Jean) to
p_ads.txt and test whether their structure is V's: first word = weekday (a + consonant), ba?o dates with day 1 =
10 June 1896, code words = page syllable + numbered consonant (+ filler ending), words shifted by +14."""
import datetime as dt
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
CONS = "bcdfgjklmnprstvxz"
DAY1 = dt.date(1896, 6, 10)
WEEKDAY = ["mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche", "lundi"]   # V: abo=Tue ... ako=Mon

rows = json.load(open(os.path.join(HERE, "..", "corpus.json"), encoding="utf-8"))
P = [r for r in rows if re.match(r"18960(6|7)\d\d-(P|Jean)$", r["ref"])]
P.sort(key=lambda r: r["ref"])
with open(os.path.join(HERE, "p_ads.txt"), "w", encoding="utf-8") as f:
    for r in P:
        for i, part in enumerate(r["ct"].split("\\n")):
            f.write(f"{r['ref']}{'b' if i else ''} | {' '.join(part.split())}\n")


def shift(w, k):
    return "".join(chr((ord(c) - 97 + k) % 26 + 97) if "a" <= c <= "z" else c for c in w)


print("ref        weekday    first word     | dates found (ba?o etc. -> day from 10 June)")
for r in P:
    d = dt.date(int(r["ref"][:4]), int(r["ref"][4:6]), int(r["ref"][6:8]))
    wd = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"][d.weekday()]
    for part in r["ct"].split("\\n"):
        toks = re.findall(r"[A-Za-zÀ-ÿ']+", part)
        first = toks[1] if toks and toks[0].lower() == "p" else toks[0]
        dates = []
        for t in toks:
            w = t.lower()
            m = re.fullmatch(r"b([aeio])([bcdfgjklmnprstvxz])([aeiou])", w)
            if m and (m.group(1), m.group(3)) in {("a", "o"), ("e", "a"), ("i", "u"), ("o", "i")}:
                n = 18 + 17 * "aeio".index(m.group(1)) + CONS.index(m.group(2))
                dates.append(f"{w}={n}->{(DAY1 + dt.timedelta(days=n - 1)).strftime('%d %b')}")
        fw = first.lower()
        cons = fw[1] if len(fw) > 1 and fw[0] == "a" and fw[1] in CONS else "?"
        hint = f"a+{cons}={WEEKDAY[CONS.index(cons)] if cons in CONS and CONS.index(cons) < 7 else '-'}" if cons != "?" else ""
        print(f"{r['ref']:14} {wd:9} {first:14} {hint:16} | {' '.join(dates)}")

print()
print("shift +14 test on tokens that are neither French-looking nor stem+consonant words:")
for r in P:
    for t in re.findall(r"[A-Za-z]+", r["ct"]):
        w = t.lower()
        if len(w) >= 5 and not re.search(r"[aeiouy]", w[:2]) or w in ("sdagotk", "oazctqdu", "ymdcquemf", "ajpdgzpnz", "gwendo", "atyl"):
            print(f"  {r['ref']} {w} -> +14: {shift(w, 14)}  +6: {shift(w, 6)}  -14: {shift(w, 12)}")
