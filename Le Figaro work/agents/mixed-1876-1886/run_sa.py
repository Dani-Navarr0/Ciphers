"""Run the CCT substitution annealer on given texts.
usage: run_sa.py LANG HOMO PASSES STEPS text1 || text2 ...
"""
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
sys.stdout.reconfigure(encoding="utf-8")
import figlib as F

lang = sys.argv[1]
homo = sys.argv[2] == "1"
passes = int(sys.argv[3])
steps = int(sys.argv[4])
texts = " ".join(sys.argv[5:]).split("||")
texts = [t.strip() for t in texts]
best = F.solve(texts, language=lang, homophonic=homo, passes=passes, steps=steps)
for fit, key, plains, alphabet in best[:3]:
    print("fit", fit)
    print(F.key_table(alphabet, key))
    for lo in F.lay_over(texts, plains):
        print(lo)
    print()
