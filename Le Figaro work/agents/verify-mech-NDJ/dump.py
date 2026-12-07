import json, sys
sys.stdout.reconfigure(encoding="utf-8")
refs = ["18790603-NDJ", "18790606-NDJ", "18800322", "18810414", "18810424", "18820211", "18820405",
        "18820407-2", "18820415", "18820812", "18830327", "18831115"]
C = json.load(open(r"C:\Users\daniel.navarro\Documents\Figaro_work\corpus.json", encoding="utf-8"))
by = {}
for a in C:
    by.setdefault(a["ref"], []).append(a)
for r in refs:
    for a in by.get(r, []):
        print(r, "|", a["date"], "|", repr(a["ct"]), "| extra:", repr(a["extra"]), "|", a["file"])
    if r not in by:
        print(r, "MISSING")
