"""Compare the free CCT homophonic solution (4 passes x 2M steps, '|' ignored) with the hand rule."""
import sys
import time

sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\Jane")
import figlib as F
from jane_solver import num2letter

a06, a08 = F.ads(["18860906-Jane", "18860908-Jane"])
t06 = a06["ct"].rpartition("—")[0].replace("1925", "")
t08 = a08["ct"].rpartition("—")[0].replace("1 1.46.", "11.46.", 1)
texts = [t06, t08]
t0 = time.time()
best = F.solve(texts, language="french", homophonic=True, passes=8, steps=3_000_000, ignore="|")
print("time", round(time.time() - t0, 1))
fit, key, plains, alphabet = best[0]
rule = {s: num2letter(int(s)) for s in alphabet}
got = {s: F.ALPHA[key[i]] for i, s in enumerate(alphabet)}
wrong = [s for s in alphabet if rule[s] != got[s]]
print("best fitness", round(fit, 1), "symbols", len(alphabet), "wrong symbols", len(wrong), wrong)
toks = F.tokens(texts, ignore="|")
n = sum(len(t) for t in toks)
nbad = sum(1 for t in toks for c in t.codes if alphabet[c] in wrong)
print("letters", n, "wrong letters", nbad)
for p in plains:
    print(p)
