"""Integrity check of the repo after save.sh (run before every commit).

python -I check.py
Checks: every ad in final.json has its .md and scan in its 'to be reported' folder and is gone from
'Le Figaro Unsolved'; unsolved README rows = files = 896 - saved; main solutions_list.txt = 300 + verified,
one line per solved ad (all folders), no duplicates; 'to be reported' list = verified ads; ads that went back
to unsolved are identical to the base commit a1b0427. Exit code 1 on any problem."""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.environ.get("CIPHERS_REPO", os.path.dirname(HERE))
T = os.path.join(REPO, "Solved", "Le Figaro", "to be reported")
U = os.path.join(REPO, "Le Figaro Unsolved")
S = os.path.join(REPO, "Solved", "Le Figaro")

final = json.load(open(os.path.join(HERE, "final.json"), encoding="utf-8"))
corpus = {r["ref"]: r for r in json.load(open(os.path.join(HERE, "corpus.json"), encoding="utf-8"))}
problems = []
saved = verified = 0
for fam in final["families"]:
    for a in fam["ads"]:
        saved += 1
        verified += not a.get("pending")
        f = corpus[a["ref"]]["file"]
        if not os.path.exists(os.path.join(T, fam["folder"], f)):
            problems.append(f"missing report {fam['folder']}/{f}")
        if not os.path.exists(os.path.join(T, fam["folder"], "images", a["ref"] + ".jpg")):
            problems.append(f"missing scan {a['ref']}")
        if os.path.exists(os.path.join(U, f)):
            problems.append(f"still in unsolved: {f}")
rows = sum(1 for l in open(os.path.join(U, "README.md"), encoding="utf-8") if re.match(r"\| \d+ \|", l))
files = sum(1 for x in os.listdir(U) if x.endswith(".md") and x != "README.md")
if not rows == files == 896 - saved:
    problems.append(f"unsolved: README rows {rows}, files {files}, expected {896 - saved}")
main = [l for l in open(os.path.join(S, "solutions_list.txt"), encoding="utf-8").read().splitlines() if l.strip()]
tbr = [l for l in open(os.path.join(T, "solutions_list.txt"), encoding="utf-8").read().splitlines() if l.strip()]
refs = [l.split(" - ", 1)[0] for l in main]
ads = set()
for d, _, fs in os.walk(S):
    for f in fs:
        m = re.match(r".+ - (.+)\.md$", f)
        if m and f != "README.md":
            ads.add(m.group(1))
pending_refs = {a["ref"] for fam in final["families"] for a in fam["ads"] if a.get("pending")}
if len(main) != 300 + verified:
    problems.append(f"main solutions_list has {len(main)} lines, expected {300 + verified}")
if len(refs) != len(set(refs)):
    problems.append("duplicate lines in the main solutions_list")
if set(refs) != ads - pending_refs:
    problems.append(f"main list vs solved ad files differ: {sorted((ads - pending_refs) ^ set(refs))[:10]}")
if len(tbr) != verified or not all(l in main for l in tbr):
    problems.append("'to be reported' solutions_list does not match the verified ads")
changed = subprocess.run(["git", "-C", REPO, "diff", "--name-only", "a1b0427", "--", "Le Figaro Unsolved"],
                         capture_output=True, text=True).stdout.split("\n")
bad_unsolved = [p for p in changed if p.endswith(".md") and not p.endswith("README.md")
                and os.path.exists(os.path.join(REPO, p))]
if bad_unsolved:
    problems.append(f"unsolved ad files changed since a1b0427: {bad_unsolved[:5]}")
print(f"saved {saved} (verified {verified}, pending {saved - verified}); unsolved {files}; "
      f"main list {len(main)}; to-be-reported list {len(tbr)}; problems {len(problems)}")
for p in problems:
    print("  PROBLEM:", p)
sys.exit(1 if problems else 0)
