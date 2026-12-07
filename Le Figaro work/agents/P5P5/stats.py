import sys
from collections import Counter
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

refs = ["18761014-R", "18761015-P", "18761104-P", "18761202-P5P5"]
ads = F.ads(refs)
allc = Counter()
for a in ads:
    print(a["ref"], a["date"], repr(a["ct"]))
    t = a["ct"].lower()
    c = Counter(ch for ch in t if ch.isalnum())
    print("  ", sorted(c.items(), key=lambda x: -x[1]))
    if a["ref"] != "18761014-R":
        allc.update(c)
print("ALL (without 1014 dup):", sorted(allc.items(), key=lambda x: -x[1]))
print("letters used:", "".join(sorted(k for k in allc if k.isalpha())))
print("letters unused:", "".join(ch for ch in "abcdefghijklmnopqrstuvwxyz" if ch not in allc))
for a in ads:
    words = a["ct"].lower().replace(".", "").split()
    print(a["ref"], [len(w) for w in words])
