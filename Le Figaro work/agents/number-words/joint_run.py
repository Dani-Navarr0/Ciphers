import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\number-words")
from patt import joint, candidates
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

groups = {}
for arg in sys.argv[2:]:
    pass
maxrank = int(sys.argv[1])
ws = [[int(x) for x in w.split(".")] for w in sys.argv[2].split("|")]
for w in ws:
    print(".".join(map(str, w)), len(candidates(w, maxrank)))
sols = joint(ws, maxrank=maxrank, limit=int(sys.argv[3]) if len(sys.argv) > 3 else 30)
sols.sort(key=lambda s: s[0])
for cost, ch in sols[:30]:
    print(cost, " ".join(ch[i] for i in range(len(ws))))
