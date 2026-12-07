"""18760902-Jean: digits 4 5 6 7 = vowels (every permutation), a = è, f = é, letters free
(hill-climb on French 5-grams). Prints the best results overall."""
import sys, random, string, itertools
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
sys.stdout.reconfigure(encoding="utf-8")
import figlib as F
import ngram_scoring as ng

m = F.model("french")
AZ = string.ascii_uppercase
ct = "zaev 7q m46qn m646mvqvafv 7n 7nqfm 46qvaqscm5z"
syms = [c for c in ct if c.isalnum()]
letters = sorted(set(c for c in syms if c.isalpha()) - {"a", "f"})


def sc(full):
    p = "".join(full[c] for c in syms)
    return ng.ngram_total(ng.text_to_codes(p), m.scores, 5), p


results = []
for perm in itertools.permutations("AEIOU", 4):
    fixed = dict(zip("4567", perm)); fixed["a"] = "E"; fixed["f"] = "E"
    best = None
    for r in range(12):
        rnd = random.Random(r)
        key = {c: rnd.choice("BCDFGHJLMNPQRSTVXZ") for c in letters}
        full = dict(fixed); full.update(key)
        cur, _ = sc(full)
        improved = True
        while improved:
            improved = False
            for c in letters:
                for L in AZ:
                    old = full[c]
                    if L == old:
                        continue
                    full[c] = L
                    s, _ = sc(full)
                    if s > cur:
                        cur = s; improved = True
                    else:
                        full[c] = old
        s, p = sc(full)
        if best is None or s > best[0]:
            best = (s, p, perm)
    results.append(best)
results.sort(key=lambda r: -r[0])
for s, p, perm in results[:12]:
    it = iter(p)
    print(s, perm, "".join(next(it) if ch.isalnum() else ch for ch in ct))
