"""Can the CCT annealer solve ~155 letters of the old L.C.15 telegraph PLAINTEXT under a random simple key?"""
import sys, random, time
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

P = ["TRISTEVOUSADTOUJVBDESNOUVMTENBAI", "RECLETRSTEBENTADVBMBREVBIENTPAR", "ECRIVPARPRAVVENDTADVBMBRECLET",
     "PARTLUNDCRAIGNPASECRTADVBMB", "RECLETNULCHASSPENSQTOITADFOLVBMB", "MERCLETAMIADORRENTRLUNDPARVBMB"]
print(sum(map(len, P)))
rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
AZ = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
perm = list("abcdefghijklmnopqrstuvwxyz")
rnd.shuffle(perm)
key = dict(zip(AZ, perm))
texts = [" ".join(key[c] for c in p) for p in P]
t0 = time.time()
best = F.solve(texts, language="french", homophonic=False, passes=8, steps=1_500_000)
for fit, k, plains, alph in best[:3]:
    print(round(fit, 1), plains)
print(round(time.time() - t0, 1))
