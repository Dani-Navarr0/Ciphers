import sys, collections, re
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

REFS = ["18810816-LC15", "18810830-LC15", "18810918-LC15", "18810928-LC15", "18811018-LC15", "18820702-LC15"]
ads = F.ads(REFS)
allc = collections.Counter()
for a in ads:
    ct = F.cipher_part(a["ct"], drop_heading=True)
    s = re.sub(r"[^A-Za-z0-9]", "", ct).lower()
    print(a["ref"], repr(a["ct"]), len(s))
    allc.update(s)
print(sorted(allc.items(), key=lambda x: -x[1]))
print(len(allc), sum(allc.values()))
# bigrams/trigrams recurring
grams = collections.Counter()
for a in ads:
    s = re.sub(r"[^A-Za-z0-9]", "", F.cipher_part(a["ct"], drop_heading=True)).lower()
    for n in (2, 3, 4):
        for i in range(len(s) - n + 1):
            grams[s[i:i + n]] += 1
print([(g, c) for g, c in grams.most_common(80) if c > 1 and len(g) > 2])
print([(g, c) for g, c in grams.most_common(60) if c > 2 and len(g) == 2])
