"""Independent check: CCT substitution annealer (French 5-grams) on 18800229 body (signature dropped)."""
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
ct = "2v1h 5031, 98d9 s80 z80v1dh, s5 i71, 5 zv10989."
for homo in (False, True):
    res = F.solve([ct], language="french", homophonic=homo, passes=4, steps=400_000)
    for fit, key, plains, alpha in res:
        print(homo, round(fit, 1), plains[0])
