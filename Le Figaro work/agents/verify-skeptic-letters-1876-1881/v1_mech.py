"""Skeptic check 1: mechanical decryption, claimed score, timing of spsub, key-structure look."""
import sys, time
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\letters-1876-1881")
import numpy as np
import spsub as S

CT = "El bjd sjglh rkln kij br hlbieala tlpretl elnhd bsj pleaievl gijxijh rtdlj"
KEY = dict(a="S", b="P", d="I", e="N", g="T", h="R", i="O", j="U", k="V", l="E", n="C", p="M", r="A", s="L", t="D", v="G", x="J")
pt = "".join(KEY.get(c.lower(), "?") if c.isalpha() else c for c in CT)
print("decrypt:", pt)
letters = [c for c in CT.lower() if c.isalpha()]
print("letters:", len(letters), "distinct:", len(set(letters)), "words:", len(CT.split()))

# score of claimed plaintext with the spaced model (same normalisation as spsub)
T = S.table("french")
codes = S.encode(pt)
W = S.windows(codes)
ident = np.array(list(range(27)))
print("claimed score per window: %.2f" % (T[(ident[W] * S.POW).sum(1)].sum() / len(W)))

# with the s restored: compare
full = "NE PUIS LUTTER AVEC VOUS PAS REPONSES DEMANDE NECRIS PLUS MENSONGE TOUJOURS ADIEU"
c2 = S.encode(full); W2 = S.windows(c2)
print("restored-s text score: %.2f" % (T[(ident[W2] * S.POW).sum(1)].sum() / len(W2)))

# cipher a..z -> plain
inv = "".join(KEY.get(chr(97 + i), "_") for i in range(26))
print("cipher abc..z -> plain:", inv)
fwd = {v: k for k, v in KEY.items()}
print("plain ABC..Z -> cipher:", "".join(fwd.get(chr(65 + i), "_") for i in range(26)))

t0 = time.time()
res = S.solve_spaced(CT, "french", restarts=3, steps=100000, seed=7)
print("3x100k time %.1fs" % (time.time() - t0))
for sc, k, p in res:
    print("%.1f %s" % (sc, p))
