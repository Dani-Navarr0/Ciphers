"""Word-pattern dictionary search over enciphered number words (joint consistent assignment).
Dictionary: CCT Dictionaries/french.txt (Leipzig, frequency order, accents stripped)."""
import sys, re, os
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import figlib as F

DICT = os.path.join(F.CCT, "Dictionaries", os.environ.get("LANGDICT", "french") + ".txt")


def pattern(seq):
    m = {}
    return tuple(m.setdefault(x, len(m)) for x in seq)


_fr = None


def french_rank():
    global _fr
    if _fr is None:
        _fr = {}
        for i, line in enumerate(open(DICT, encoding="utf-8", errors="replace")):
            w = F.strip_accents(line.strip()).upper()
            if w.isalpha() and w not in _fr:
                _fr[w] = i
    return _fr


def candidates(seq, maxrank=90000):
    p = pattern(seq)
    out = [(r, w) for w, r in french_rank().items() if len(w) == len(seq) and pattern(w) == p and r < maxrank]
    out.sort()
    return out


def joint(words, maxrank=30000, limit=20, maxcand=400):
    """Backtracking: assign dictionary words to number words with one consistent simple-substitution key."""
    order = sorted(range(len(words)), key=lambda i: len(candidates(words[i], maxrank)) / (len(set(words[i])) + 1))
    cands = {i: [w for r, w in candidates(words[i], maxrank)][:maxcand] for i in range(len(words))}
    sols = []

    def rec(k, key, inv, chosen, cost):
        if len(sols) >= limit:
            return
        if k == len(order):
            sols.append((cost, dict(chosen)))
            return
        i = order[k]
        for w in cands[i]:
            ok = True
            add = []
            for n, c in zip(words[i], w):
                if n in key:
                    if key[n] != c:
                        ok = False
                        break
                elif c in inv and inv[c] != n:
                    ok = False
                    break
                elif n not in key:
                    key[n] = c
                    inv[c] = n
                    add.append(n)
            if ok:
                chosen[i] = w
                rec(k + 1, key, inv, chosen, cost + french_rank()[w])
                del chosen[i]
            for n in add:
                del inv[key[n]]
                del key[n]

    rec(0, {}, {}, {}, 0)
    return sols


if __name__ == "__main__":
    for s in sys.argv[1:]:
        seq = [int(x) for x in s.split(".")]
        c = candidates(seq)
        print(s, len(c), [w for n, w in c[:50]])
