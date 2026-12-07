"""Joint word-pattern search with dynamic ordering (fewest consistent candidates first).
usage: joint2.py maxrank "w1|w2|..." [limit] [allow_prefix_words e.g. 0,3]  (LANGDICT env = dictionary)
Words listed in allow_prefix may be abbreviations: they match any dictionary-word prefix of that length."""
import sys, os
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\number-words")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
from patt import french_rank, pattern

maxrank = int(sys.argv[1])
ws = [[int(x) for x in w.split(".")] for w in sys.argv[2].split("|")]
limit = int(sys.argv[3]) if len(sys.argv) > 3 else 50
pref = set(int(x) for x in sys.argv[4].split(",")) if len(sys.argv) > 4 and sys.argv[4] else set()
R = {w: r for w, r in french_rank().items() if r < maxrank}
prefR = {}
for w, r in R.items():
    for k in range(1, len(w)):
        p = w[:k]
        if r < prefR.get(p, 10 ** 9):
            prefR[p] = r
cands = []
for i, w in enumerate(ws):
    p = pattern(w)
    src = dict(R)
    if i in pref:
        for q, r in prefR.items():
            if q not in src or src[q] > r:
                src[q] = r
    cands.append(sorted([(r, x) for x, r in src.items() if len(x) == len(w) and pattern(x) == p]))
for w, c in zip(ws, cands):
    print(".".join(map(str, w)), len(c))
sols = []
nodes = [0]


def consistent(w, word, key, inv):
    for n, c in zip(w, word):
        if n in key:
            if key[n] != c:
                return False
        elif c in inv and inv[c] != n:
            return False
    return True


def rec(remaining, key, inv, chosen, cost):
    nodes[0] += 1
    if len(sols) >= limit or nodes[0] > 3_000_000:
        return
    if not remaining:
        sols.append((cost, dict(chosen)))
        return
    best_i, best_list = None, None
    for i in remaining:
        lst = [(r, x) for r, x in cands[i] if consistent(ws[i], x, key, inv)]
        if best_list is None or len(lst) < len(best_list):
            best_i, best_list = i, lst
            if not lst:
                return
    for r, x in best_list:
        add = []
        for n, c in zip(ws[best_i], x):
            if n not in key:
                key[n] = c; inv[c] = n; add.append(n)
        chosen[best_i] = x
        rec([j for j in remaining if j != best_i], key, inv, chosen, cost + r)
        del chosen[best_i]
        for n in add:
            del inv[key[n]]; del key[n]


rec(list(range(len(ws))), {}, {}, {}, 0)
sols.sort(key=lambda s: s[0])
print("solutions:", len(sols), "nodes:", nodes[0])
for cost, ch in sols[:limit]:
    print(cost, " ".join(ch[i] for i in range(len(ws))))
