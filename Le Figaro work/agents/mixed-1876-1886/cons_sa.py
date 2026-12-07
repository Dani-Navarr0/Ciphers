"""Constrained hill-climb: some cipher symbols have a fixed plaintext letter, the others (free)
are optimised for a 5-gram score.  usage:
  cons_sa.py LANG "ciphertext" "fixed spec" [restarts]
fixed spec: 'id' = letters map to themselves (upper case of the letter), or 'shift:k' = letters
shifted by k on 26 letters, or a list like 'a=E,b=X'. Digits (and any symbol not fixed) are free."""
import sys, random, string, re
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
sys.stdout.reconfigure(encoding="utf-8")
import figlib as F
import ngram_scoring as ng

lang, ct, spec = sys.argv[1], sys.argv[2], sys.argv[3]
restarts = int(sys.argv[4]) if len(sys.argv) > 4 else 30
m = F.model(lang)
AZ = string.ascii_uppercase
syms = [c for c in ct.lower() if c.isalnum()]
fixed = {}
if spec == "id":
    for c in set(syms):
        if c.isalpha():
            fixed[c] = c.upper()
elif spec.startswith("shift:"):
    k = int(spec[6:])
    for c in set(syms):
        if c.isalpha():
            fixed[c] = AZ[(ord(c) - 97 + k) % 26]
elif spec.startswith("rev:"):
    k = int(spec[4:])
    for c in set(syms):
        if c.isalpha():
            fixed[c] = AZ[(25 - (ord(c) - 97) + k) % 26]
elif spec:
    for item in spec.split(","):
        a, b = item.split("=")
        fixed[a] = b
free = sorted(set(syms) - set(fixed))


def plain(key):
    return "".join(key.get(c, fixed.get(c, "?")) for c in syms)


def sc(key):
    p = plain(key)
    codes = ng.text_to_codes(p)
    return ng.ngram_total(codes, m.scores, 5)


best_all = []
for r in range(restarts):
    rnd = random.Random(r)
    key = {c: rnd.choice(AZ) for c in free}
    cur = sc(key)
    improved = True
    while improved:
        improved = False
        for c in free:
            for L in AZ:
                if L == key[c]:
                    continue
                old = key[c]
                key[c] = L
                s = sc(key)
                if s > cur:
                    cur = s
                    improved = True
                else:
                    key[c] = old
    best_all.append((cur, dict(key)))
best_all.sort(key=lambda x: -x[0])
seen = set()
for s, key in best_all[:8]:
    p = plain(key)
    if p in seen:
        continue
    seen.add(p)
    # lay over the original text
    it = iter(p)
    out = "".join(next(it) if ch.isalnum() else ch for ch in ct)
    print(s, " ".join("%s=%s" % (c, key[c]) for c in free), "|", out)
