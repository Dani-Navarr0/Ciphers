"""Does the CCT homophonic substitution engine recover the Jane key without the hand-found rule?"""
import sys
import time

sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

a06, a08 = F.ads(["18860906-Jane", "18860908-Jane"])
t06 = a06["ct"].rpartition("—")[0].replace("1925", "")
t08 = a08["ct"].rpartition("—")[0].replace("1 1.46.", "11.46.", 1)
texts = [t06, t08]
toks = F.tokens(texts)
print("alphabet size", len(toks[0].alphabet), toks[0].alphabet[:60])
t0 = time.time()
best = F.solve(texts, language="french", homophonic=True, passes=4, steps=2_000_000)
print("time", round(time.time() - t0, 1))
for fit, key, plains, alphabet in best[:2]:
    print(fit)
    print(F.key_table(alphabet, key))
    for p in plains:
        print(p)
