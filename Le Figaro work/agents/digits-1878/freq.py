import re, sys
from collections import Counter
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")

MDG = {
 "18780928-MDG": "57 108810 30 1060109054 29-406 123 10 64 40 10 10",
 "18781109-MDG": "40101604 901054510 12310 6080101410 96 50 110 30 10 510 3650241 40863010 91039010 110 90873 510 50 241 4604",
 "18790510-GDM": "96 50 110 10 40561 57 10 3 71 36 9 10 6 3 40 4 19 10 5 106 0 14 3 90235 10 11035 695 10 64 40 10 4024 105 9 10 30 108 103 90 10 110",
 "18780608-GPM": "105 70643404404",
 "18780707-GDMP": "9086930782750110",
}

def suffix_split(s):
    return re.findall(r"[1-9]0*", s)

def prefix_split(s):
    return re.findall(r"0*[1-9]", s)

if __name__ == "__main__":
    allc = Counter()
    dig = Counter()
    for ref, t in MDG.items():
        cat = re.sub(r"\D", "", t)
        dig.update(cat)
        toks = suffix_split(cat)
        allc.update(toks)
        print(ref, len(cat), "digits;", " ".join(toks))
        # check leftover leading zeros
        if cat.startswith("0"):
            print("  starts with 0!")
    print("digit freq", sorted(dig.items(), key=lambda x: -x[1]))
    print("suffix codes", sorted(allc.items(), key=lambda x: -x[1]), "n=", sum(allc.values()), "types", len(allc))
    # per word parse (spaces kept)
    for ref, t in MDG.items():
        words = re.findall(r"\d+", t)
        print(ref, [suffix_split(w) if not w.startswith("0") else ["!" + w] for w in words])
