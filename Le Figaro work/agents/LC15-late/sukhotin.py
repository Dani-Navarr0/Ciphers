import collections
BODIES = {
    "18810816": "rianvmgitmrv4w3trtiuik;ao",
    "18810830": "tigik?etmrec2peivghwia;ac9vo",
    "18810918": "ontpn;zsq8eear9e25dw2?6ndtmeeivao",
    "18810928": "unpnz;tnzgitrianv?antdeivead4tao",
    "18811018": "w2o7l4t9b8eiv9otw4pasdde7btnte9vo",
    "18820702": "5uadliutdtync8wyremdwytwia6ivste3w3t",
}
import sys
keep_punct = len(sys.argv) > 1
texts = [b if keep_punct else b.replace(";", "").replace("?", "") for b in BODIES.values()]
syms = sorted(set("".join(texts)))
M = {a: collections.Counter() for a in syms}
for t in texts:
    for x, y in zip(t, t[1:]):
        if x != y:
            M[x][y] += 1
            M[y][x] += 1
vowels = set()
sums = {a: sum(M[a].values()) for a in syms}
while True:
    cand = max((a for a in syms if a not in vowels), key=lambda a: sums[a])
    if sums[cand] <= 0:
        break
    vowels.add(cand)
    for b in syms:
        if b not in vowels:
            sums[b] -= 2 * M[b][cand]
print("vowel-like:", sorted(vowels))
print("consonant-like:", sorted(set(syms) - vowels))
cnt = collections.Counter("".join(texts))
for a in sorted(syms, key=lambda a: -cnt[a]):
    nb = M[a]
    print(a, cnt[a], "neighbours:", "".join(sorted(nb.elements())))
