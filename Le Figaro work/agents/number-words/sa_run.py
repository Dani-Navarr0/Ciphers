"""Run the CCT substitution annealer on groups of number-word ads (numbers separated by spaces)."""
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\number-words")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import figlib as F
from shifts import ADS

refs = sys.argv[1].split(",")
homo = sys.argv[2] == "h" if len(sys.argv) > 2 else False
passes = int(sys.argv[3]) if len(sys.argv) > 3 else 4
steps = int(sys.argv[4]) if len(sys.argv) > 4 else 600000
texts = []
for r in refs:
    # numbers separated by spaces, words by " / "
    texts.append(" / ".join(" ".join(w.split(".")) for w in ADS[r].split("|")))
toks = F.tokens(texts, digits="numbers") if False else None
print(texts)
best = F.solve(texts, language="french", homophonic=homo, passes=passes, steps=steps, digits="numbers")
for fit, key, plains, alphabet in best[:3]:
    print(round(fit, 1), F.key_table(alphabet, key))
    for t, p in zip(texts, plains):
        print("   ", p)
