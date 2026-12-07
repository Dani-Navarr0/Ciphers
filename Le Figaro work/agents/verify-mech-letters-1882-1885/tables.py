import json, sys
sys.stdout.reconfigure(encoding="utf-8")
ALPH = "ABCDEFGHIJKLMNOPQRSTUVXYZ"
claimed = {
    "atbash": "z y x v u t s r q p o n m l k j i h g f e d c b a",
    "-8": "r s t u v x y z a b c d e f g h i j k l m n o p q",
    "+1": "b c d e f g h i j k l m n o p q r s t u v x y z a",
    "+4": "e f g h i j k l m n o p q r s t u v x y z a b c d",
}
mine = {
    "atbash": " ".join(ALPH[24 - i].lower() for i in range(25)),
    "-8": " ".join(ALPH[(i - 8) % 25].lower() for i in range(25)),
    "+1": " ".join(ALPH[(i + 1) % 25].lower() for i in range(25)),
    "+4": " ".join(ALPH[(i + 4) % 25].lower() for i in range(25)),
}
for k in claimed:
    print(k, "table matches:", claimed[k] == mine[k])

corpus = json.load(open(r"C:\Users\daniel.navarro\Documents\Figaro_work\corpus.json", encoding="utf-8"))
for a in corpus:
    if a["ref"].startswith("18860415") or a["ref"].endswith("ArH") or a["ref"].endswith("AZ15"):
        print(a["ref"], "|", a["ct"])
        for s in (1,):
            print("   +1 decode:", " ".join("".join(ALPH[(ALPH.index(c) - s) % 25] if c in ALPH else c for c in w.upper()) for w in a["ct"].split()))
