"""Rank the claimed reading among all dictionary-consistent keys by French 5-gram score, then run the CCT
annealer from scratch on the real ad and on shuffled copies (one key, numbers as symbols)."""
import random
import sys

sys.argv = [sys.argv[0], "90731", "0"]
import patsearch as P  # noqa: E402

sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F  # noqa: E402

sols, _ = P.search(P.WORDS, deadline=60)
scored = sorted(((F.score(s.replace(" ", "")), s) for s in sols), reverse=True)
claim = "SERAI PARI VENDREDI ECRI SUI INQUIET DUNE LE TAIME"
rank = [s for _, s in scored].index(claim) + 1 if claim in sols else None
print("dictionary-consistent keys:", len(sols), "| claimed (57=L) rank by 5-gram:", rank)
for sc, s in scored[:12]:
    print(f"  {sc:6.1f}  {s}")

# Annealer from scratch: real ad (28 left out) and shuffled copies.
flat = [n for w in P.WORDS for n in w]
lens = [len(w) for w in P.WORDS]


def as_text(ws):
    return " — ".join(".".join(str(n) for n in w) for w in ws)


tok = F.tokens([as_text(P.WORDS)])[0]
print("symbols seen by the engine:", tok.alphabet if hasattr(tok, "alphabet") else tok)
best = F.solve([as_text(P.WORDS)], language="french", passes=4, steps=600_000)
for fit, key, plains, alpha in best[:2]:
    print("REAL", round(fit, 1), plains[0])
rng = random.Random(3)
for s in range(3):
    f = flat[:]
    rng.shuffle(f)
    ws, i = [], 0
    for L in lens:
        ws.append(f[i:i + L])
        i += L
    b = F.solve([as_text(ws)], language="french", passes=4, steps=600_000)
    print("SHUF", s, round(b[0][0], 1), b[0][2][0])
