"""Fill unknown cipher letters of an R ad by exhaustive search with the French 5-gram model.
python rfill.py "ciphertext" "known c=P ..." "unknown letters" """
import sys, itertools
import numpy as np
from lib import *

ct = "".join(c for c in sys.argv[1] if c.isalpha())
known = {kv.split("=")[0]: kv.split("=")[1].upper() for kv in sys.argv[2].split()}
unk = list(sys.argv[3])
POW5 = np.array([26 ** 4, 26 ** 3, 26 ** 2, 26, 1], dtype=np.int64)
T = np.frombuffer(bytes(F.model("french").scores), dtype=np.uint8).astype(np.int64)
base = np.array([ord(known[c]) - 65 if c in known else -1 for c in ct])
pos = {u: np.array([i for i, c in enumerate(ct) if c == u]) for u in unk}
combos = np.array(list(itertools.product(range(26), repeat=len(unk))))
P = np.tile(base, (len(combos), 1))
for j, u in enumerate(unk):
    P[:, pos[u]] = combos[:, j:j + 1]
L = len(ct)
idx = sum(P[:, i:L - 4 + i] * POW5[i] for i in range(5))
sc = T[idx].sum(1) / (L - 4)
order = np.argsort(-sc)[:25]
for o in order:
    print(f"{sc[o]:.1f}", " ".join(f"{u}={chr(65 + combos[o][j])}" for j, u in enumerate(unk)),
          "".join(chr(65 + x) for x in P[o]))
