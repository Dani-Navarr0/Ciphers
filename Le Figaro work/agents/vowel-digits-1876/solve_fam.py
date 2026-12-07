"""Run the CCT substitution annealer on the enciphered tokens of one or more families.
python solve_fam.py FAM[,FAM] [passes] [steps] [homophonic 0/1]"""
import sys
import time
from common import FAM, F

fams = sys.argv[1].split(",")
passes = int(sys.argv[2]) if len(sys.argv) > 2 else 4
steps = int(sys.argv[3]) if len(sys.argv) > 3 else 600000
homo = len(sys.argv) > 4 and sys.argv[4] == "1"
texts = [" ".join(t.replace(".", "") for t in FAM[f]) for f in fams]
t0 = time.time()
best = F.solve(texts, language="french", homophonic=homo, passes=passes, steps=steps)
for fit, key, plains, alphabet in best:
    print(round(fit, 2), F.key_table(alphabet, key))
    for lo in F.lay_over(texts, plains):
        print(lo)
    print()
print("time", round(time.time() - t0, 1))
