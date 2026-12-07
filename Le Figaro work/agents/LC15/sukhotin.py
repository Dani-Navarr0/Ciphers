"""Sukhotin vowel identification and contact table for the 1881-82 LC15 ads."""
import sys, re, collections
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

refs = ["18810816-LC15", "18810830-LC15", "18810918-LC15", "18810928-LC15", "18811018-LC15", "18820702-LC15"]
texts = [re.sub(r"[^0-9a-z;?]", "", re.sub(r"^.*?15\.\s*(—\s*)?", "", a["ct"]).lower()) for a in F.ads(refs)]
segs = []
for t in texts:
    segs += [s for s in re.split(r"[;?]", t) if s]
syms = sorted(set("".join(segs)))
M = {a: collections.Counter() for a in syms}
for s in segs:
    for x, y in zip(s, s[1:]):
        if x != y:
            M[x][y] += 1
            M[y][x] += 1
sums = {a: sum(M[a].values()) for a in syms}
vowels = set()
while True:
    cand = max((a for a in syms if a not in vowels), key=lambda a: sums[a])
    if sums[cand] <= 0:
        break
    vowels.add(cand)
    for b in syms:
        if b not in vowels:
            sums[b] -= 2 * M[b][cand]
print("Sukhotin vowels:", sorted(vowels))
cnt = collections.Counter("".join(segs))
for a in sorted(syms, key=lambda a: -cnt[a]):
    print(a, cnt[a], dict(M[a].most_common(8)))
# bigram and trigram repeats
for n in (2, 3, 4):
    c = collections.Counter()
    for s in segs:
        for i in range(len(s) - n + 1):
            c[s[i:i + n]] += 1
    print(n, [(k, v) for k, v in c.most_common(25) if v > 1])
