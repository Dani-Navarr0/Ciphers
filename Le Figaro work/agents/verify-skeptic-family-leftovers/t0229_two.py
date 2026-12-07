"""Two wildcards anywhere (595 pairs): which readings appear that do NOT share the claimed skeleton?"""
import itertools
import sys
import time
sys.argv = [sys.argv[0], "lib"]
import importlib.util
spec = importlib.util.spec_from_file_location("t", r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\verify-skeptic-family-leftovers\t0229.py")
t = importlib.util.module_from_spec(spec)
spec.loader.exec_module(t)

pos = t.positions(t.ORDER)
t0 = time.time()
allr = {}
for a, b in itertools.combinations(pos, 2):
    for s in t.search(t.ORDER, {a, b}, limit=5000):
        allr[" ".join(s)] = t.cost(s)
    if time.time() - t0 > 160:
        print("time limit hit")
        break
print("distinct readings:", len(allr), "time", round(time.time() - t0, 1))
claimed = lambda w: w[1] == "ANGE" and w[2] == "TOUT" and w[4] == "BONHEUR" and w[8] == "BIENTOT"
other = {r: c for r, c in allr.items() if not claimed(r.split())}
print("readings without ANGE/TOUT/BONHEUR/BIENTOT:", len(other))
for r, c in sorted(other.items(), key=lambda x: x[1])[:40]:
    print(round(c, 1), r)
print("best with claimed skeleton:")
for r, c in sorted(((r, c) for r, c in allr.items() if claimed(r.split())), key=lambda x: x[1])[:10]:
    print(round(c, 1), r)
