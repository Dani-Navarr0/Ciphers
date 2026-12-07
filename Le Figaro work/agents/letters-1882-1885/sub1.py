"""Simple substitution (CCT engine) on one or more texts: sub1.py lang passes steps text1 [text2 ...]"""
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

lang = sys.argv[1]
passes = int(sys.argv[2])
steps = int(sys.argv[3])
texts = sys.argv[4:]
best = F.solve(texts, language=lang, homophonic=False, passes=passes, steps=steps, letters_only=True)
seen = set()
for fit, key, plains, alphabet in best:
    if tuple(plains) in seen:
        continue
    seen.add(tuple(plains))
    print(round(fit, 1), " | ".join(plains))
    print("   ", F.key_table(alphabet, key).replace("\n", " / "))
