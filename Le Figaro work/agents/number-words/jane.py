import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\number-words")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import figlib as F
from shifts import ADS, words
A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
def jane(n, base):
    # base: number of A in the position rule (Jane: A=0)
    if 30 <= n <= 39: return "A"
    if 40 <= n <= 49: return "E"
    if 50 <= n <= 59: return "I"
    if 60 <= n <= 69: return "O"
    if 70 <= n <= 79: return "U"
    if n == 25: return "A"
    i = n - base
    return A[i] if 0 <= i < 26 else "?"
for ref in ADS:
    ws = words(ref)
    best = []
    for base in range(-3, 4):
        out = ["".join(jane(n, base) for n in w) for w in ws]
        best.append((F.score("".join(out)), base, " ".join(out)))
    best.sort(reverse=True)
    print(ref, best[0])
