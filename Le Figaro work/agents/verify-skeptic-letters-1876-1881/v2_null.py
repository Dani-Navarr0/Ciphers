"""Skeptic check 2: null test. Shuffle the cipher letters of the ad (same word lengths, same letter
counts, so the same number of free key choices), run the same word-break-aware annealer, and record the best
score and reading. If shuffled noise reaches ~95 the claimed reading is not distinguishable from a fit.
python v2_null.py NSHUF RESTARTS STEPS SEED"""
import sys, random, time
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\letters-1876-1881")
import spsub as S

CT = "El bjd sjglh rkln kij br hlbieala tlpretl elnhd bsj pleaievl gijxijh rtdlj"
n, R, ST, seed = (int(x) for x in sys.argv[1:5])
rng = random.Random(seed)
words = CT.lower().split()
letters = [c for c in "".join(words)]
t0 = time.time()
for i in range(n):
    rng.shuffle(letters)
    out, p = [], 0
    for w in words:
        out.append("".join(letters[p:p + len(w)]))
        p += len(w)
    txt = " ".join(out)
    res = S.solve_spaced(txt, "french", restarts=R, steps=ST, seed=seed * 100 + i)
    print("SHUF %d  %s" % (i, txt))
    for sc, k, pl in res[:2]:
        print("   %.1f  %s" % (sc, pl))
    sys.stdout.flush()
print("time %.0fs" % (time.time() - t0))
