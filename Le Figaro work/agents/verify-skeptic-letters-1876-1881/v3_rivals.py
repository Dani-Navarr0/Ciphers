"""Skeptic check 3: (a) rival readings of the real ad (distinct keys, top scores);
(b) chance that a random key shows a dictionary word in the run of consecutive cipher letters g-h-i-j-k-l
(the claimed key reads T R O U V E there), plain letters drawn with French frequencies."""
import sys, random, time
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\letters-1876-1881")
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import spsub as S
import figlib as F

CT = "El bjd sjglh rkln kij br hlbieala tlpretl elnhd bsj pleaievl gijxijh rtdlj"
t0 = time.time()
res = S.solve_spaced(CT, "french", restarts=int(sys.argv[1]), steps=100000, seed=int(sys.argv[2]))
seen = {}
for sc, k, p in res:
    seen.setdefault(p, sc)
for p, sc in sorted(seen.items(), key=lambda x: -x[1])[:8]:
    print("%.1f  %s" % (sc, p))
print("anneal time %.0fs" % (time.time() - t0))

# (b) random-key chance of a word in the 6-run g..l
W = F.words()
w6 = {w for w in W if len(w) == 6 and len(set(w)) == 6}
w5 = {w for w in W if len(w) == 5 and len(set(w)) == 5}
print("6-letter distinct-letter words:", len(w6), " 5-letter:", len(w5), " TROUVE in set:", "TROUVE" in W, " SPHINX:", "SPHINX" in W)
freq = dict(E=17.3, A=8.2, S=7.9, I=7.3, T=7.2, N=7.1, R=6.6, U=6.3, L=5.5, O=5.4, D=3.7, C=3.3, M=3.0, P=3.0,
            V=1.6, Q=1.4, G=1.0, F=1.1, B=0.9, H=0.7, J=0.5, X=0.4, Y=0.3, Z=0.1, K=0.05, W=0.05)
letters, weights = list(freq), list(freq.values())
rng = random.Random(5)
N = 300000
hit6 = hit5 = 0
for _ in range(N):
    pool = letters[:]; wts = weights[:]
    seq = []
    for _ in range(6):
        c = rng.choices(range(len(pool)), weights=wts)[0]
        seq.append(pool.pop(c)); wts.pop(c)
    s = "".join(seq)
    if s in w6:
        hit6 += 1
    if s[:5] in w5 or s[1:] in w5:
        hit5 += 1
print("P(6-run is a word) = %d/%d = %.2e ; P(a 5-run is a word) = %d/%d = %.2e" % (hit6, N, hit6 / N, hit5, N, hit5 / N))
