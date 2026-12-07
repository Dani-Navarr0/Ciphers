import sys, re, collections
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

REFS = "18790603-NDJ 18790606-NDJ 18800229 18800322 18810414 18810424 18820211 18820405 18820407-2 18820415 18820812 18830327 18831115".split()
ads = F.ads(REFS)
allc = collections.Counter()
for a in ads:
    ct = a["ct"]
    c = collections.Counter(ch for ch in ct if ch.isalnum())
    print(a["ref"], len(ct), dict(c.most_common()))
    if a["ref"] != "18800229":
        allc.update(c)
print("ALL (no 18800229):", allc.most_common(), sum(allc.values()))
# word list
words = collections.Counter()
for a in ads:
    for w in re.split(r"[\s,;.!?']+", a["ct"]):
        if w: words[w] += 1
print([w for w in words.most_common() if w[1] > 1])
