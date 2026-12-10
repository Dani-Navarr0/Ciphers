# Brunswik modification D/E read literally (digit-wise add/subtract mod 10, no carry), optionally
# combined with a digit transposition (modification F). Tests the conditions used by lens 'numeric' N3/N4:
#   MON (5626) and TON (8274) must map to numbers exactly 1 apart (miro slot 12, miso slot 13, same page);
#   ETRE (3574) -> drizo slot 17 and RETOUR (7414) -> flebo slot 1 must satisfy
#   (N_RETOUR - N_ETRE) - (1 - 17) == 0 mod 17   (pages = consecutive blocks of 17).
from itertools import permutations, product
MON, TON, ETRE, RET = "5626", "8274", "3574", "7414"
def dw(g, c): return "".join(str((int(d) + k) % 10) for d, k in zip(g, c))
def pm(g, p): return "".join(g[i] for i in p)
res = {"montonl": 0, "etre_ret": 0, "both": 0, "total": 0}
for p in permutations(range(4)):
    for c in product(range(10), repeat=4):
        for order in ("add_then_perm", "perm_then_add"):
            f = (lambda g: pm(dw(g, c), p)) if order == "add_then_perm" else (lambda g: dw(pm(g, p), c))
            res["total"] += 1
            a = int(f(TON)) - int(f(MON)) == 1
            b = ((int(f(RET)) - int(f(ETRE))) + 16) % 17 == 0
            res["montonl"] += a; res["etre_ret"] += b; res["both"] += a and b
print(res)
print("chance rate for the ETRE/RETOUR residue test = 1/17 =", round(1/17, 4))
