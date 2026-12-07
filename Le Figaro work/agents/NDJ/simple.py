import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\NDJ")
from common import F, texts
lang = sys.argv[1] if len(sys.argv) > 1 else "french"
T = [t.lower() for t in texts()]
best = F.solve(T, language=lang, homophonic=False, passes=3, steps=600_000)
for fit, key, plains, alphabet in best[:2]:
    print(fit, F.key_table(alphabet, key))
    for p in F.lay_over(T, plains):
        print("  ", p)
