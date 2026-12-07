"""Word-aware simulated annealing for short number-word ciphers (simple substitution, one key for several ads).
Score = n-gram score of each word (French 5-gram, CCT model) + dictionary bonus for whole words and a smaller
bonus for word prefixes (telegram-style abbreviations).
usage: wordsa.py "w1|w2|..." [restarts] [iters] [fixed e.g. 7=E,2=A] [lang]
"""
import sys, os, math, random
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import figlib as F

LANG = sys.argv[5] if len(sys.argv) > 5 else "french"
DICT = os.path.join(F.CCT, "Dictionaries", LANG + ".txt")
AL = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

rank = {}
for i, line in enumerate(open(DICT, encoding="utf-8", errors="replace")):
    w = F.strip_accents(line.strip()).upper()
    if w.isalpha() and w not in rank and i < 60000:
        rank[w] = i
prefix = {}
for w, r in rank.items():
    for k in range(2, min(len(w), 6)):
        p = w[:k]
        if r < prefix.get(p, 10 ** 9):
            prefix[p] = r

import ngram_scoring as ng
m = F.model(LANG)
SC = m.scores


def wscore(w):
    if w in rank:
        return 6.0 + 2.0 * (1 - math.log10(rank[w] + 10) / 5) * len(w)
    if len(w) >= 2 and w in prefix and prefix[w] < 20000:
        return 1.0 + 0.6 * len(w)
    return -2.0


def score(words_plain):
    s = 0.0
    txt = "".join(words_plain)
    s += F.score(txt, LANG) * len(txt) / 25.0
    for w in words_plain:
        s += wscore(w) * 3
    return s


def main():
    ws = [[int(x) for x in w.split(".")] for w in sys.argv[1].split("|")]
    restarts = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    iters = int(sys.argv[3]) if len(sys.argv) > 3 else 20000
    fixed = {}
    if len(sys.argv) > 4 and sys.argv[4] not in ("", "-"):
        for kv in sys.argv[4].split(","):
            k, v = kv.split("=")
            fixed[int(k)] = v
    syms = sorted({n for w in ws for n in w})
    free = [s for s in syms if s not in fixed]
    results = []
    for rs in range(restarts):
        rng = random.Random(rs)
        letters = [c for c in AL if c not in fixed.values()]
        rng.shuffle(letters)
        key = dict(fixed)
        for s, c in zip(free, letters):
            key[s] = c
        spare = letters[len(free):]

        def dec(key):
            return ["".join(key[n] for n in w) for w in ws]

        cur = score(dec(key))
        best = (cur, dict(key))
        T = 6.0
        for it in range(iters):
            T = 6.0 * (1 - it / iters) + 0.05
            k2 = dict(key)
            sp = spare
            if rng.random() < 0.5 and spare:
                s = rng.choice(free)
                j = rng.randrange(len(spare))
                old = k2[s]
                k2[s] = spare[j]
                sp = spare[:j] + [old] + spare[j + 1:]
            else:
                a, b = rng.sample(free, 2) if len(free) > 1 else (free[0], free[0])
                k2[a], k2[b] = k2[b], k2[a]
            c2 = score(dec(k2))
            if c2 >= cur or rng.random() < math.exp((c2 - cur) / T):
                key, cur, spare = k2, c2, sp
                if cur > best[0]:
                    best = (cur, dict(key))
        results.append((best[0], best[1], " ".join(dec(best[1]))))
    results.sort(key=lambda r: -r[0])
    seen = set()
    for sc, key, txt in results:
        if txt in seen:
            continue
        seen.add(txt)
        print(f"{sc:7.1f} | {txt} | " + " ".join(f"{s}={key[s]}" for s in syms))


if __name__ == "__main__":
    main()
