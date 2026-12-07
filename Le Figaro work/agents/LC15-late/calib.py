"""Calibration: can the annealer read 6 OLD L.C.15 ads (~180 symbols) of the solved key?"""
import sys, time, re, collections
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

OLD = ["18800905-LC15", "18800912-LC15", "18800919-LC15", "18800926-LC15", "18801003-LC15", "18801019-LC15",
       "18801026-LC15", "18810424-LC15"]
texts = []
for a in F.ads(OLD):
    ct = a["ct"]
    body = re.sub(r"^.*?15\.\s*(—\s*)?", "", ct)
    body = re.sub(r"[^A-Za-z0-9]", "", body).lower()
    texts.append(" ".join(body))
    print(body)
c = collections.Counter("".join(t.replace(" ", "") for t in texts))
N = sum(c.values())
print("N", N, "IoC", sum(v * (v - 1) for v in c.values()) / (N * (N - 1)), "types", len(c))
t0 = time.time()
best = F.solve(texts, language="french", homophonic=False, passes=4, steps=600_000)
for fit, key, plains, alphabet in best[:2]:
    print(round(fit, 2))
    for p in plains:
        print("   ", p)
best = F.solve(texts, language="french", homophonic=True, passes=4, steps=600_000)
for fit, key, plains, alphabet in best[:2]:
    print("homo", round(fit, 2))
    for p in plains:
        print("   ", p)
print(time.time() - t0)
