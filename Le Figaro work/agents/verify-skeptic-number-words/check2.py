"""Follow-up: per-word alternatives in the real ad's full readings; more shuffled controls with the whole
dictionary; candidates for 57 and 6 in the Souci ad given the claimed table."""
import random
import sys
import time

sys.argv = [sys.argv[0], "90731", "0"]
import patsearch as P  # noqa: E402  (builds dictionary, runs the real-ad search once)

sols, _ = P.search(P.WORDS, deadline=60)
cols = list(zip(*[s.split() for s in sols]))
print("full readings (whole dictionary):", len(sols))
for i, c in enumerate(cols):
    vals = {}
    for v in c:
        vals[v] = vals.get(v, 0) + 1
    print("  word", i, P.WORDS[i], sorted(vals.items(), key=lambda kv: -kv[1])[:12])

flat = [n for w in P.WORDS for n in w]
lens = [len(w) for w in P.WORDS]
rng = random.Random(7)
hits = 0
N = 40
t = time.time()
for s in range(N):
    f = flat[:]
    rng.shuffle(f)
    ws, i = [], 0
    for L in lens:
        ws.append(f[i:i + L])
        i += L
    r, to = P.search(ws, limit=2000, deadline=6)
    if r:
        hits += 1
        print("  shuffle", s, "->", len(r), r[:2], "timeout" if to else "")
print(f"shuffles with a full dictionary reading: {hits}/{N} ({time.time()-t:.0f}s)")

# Souci ad: unknown 57 and 6 with the table fixed
T = dict(P.TABLE)
used = set(T.values())
for grp in ([11, 57, 1, 5, 7, 1, 0], [6, 13, 1, 0], [57, 1]):
    out = []
    for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        nk = dict(T)
        unk = [n for n in grp if n not in T]
        for n in unk:
            nk[n] = ch
        w = "".join(nk[n] for n in grp)
        if w in P.cands:
            out.append((ch, w, "new" if ch not in used else "homophone"))
    print("group", grp, "->", out)
