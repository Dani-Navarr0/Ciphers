"""Word-aware simple-substitution annealer (keeps word breaks).
Score = sum over words of a dictionary bonus (French list rank) + 5-gram letter score.
python wsolve.py "cipher text" [restarts] [iters] [lang] [fixed like s=E,h=T]
"""
import sys, re, math, random
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

DICT = r"C:\Users\daniel.navarro\Documents\Cipher-Cracker-Toolkit-CCT-\Dictionaries"
A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def load_dict(lang="french", n=60000):
    d = {}
    for i, w in enumerate(open(f"{DICT}\\{lang}.txt", encoding="utf-8", errors="replace")):
        w = F.strip_accents(w.strip()).upper()
        if not w.isalpha() or w in d:
            continue
        if len(w) == 1 and w not in ("A", "Y", "O"):
            continue
        d[w] = i
        if len(d) >= n:
            break
    return d


def main():
    ct = sys.argv[1]
    restarts = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    iters = int(sys.argv[3]) if len(sys.argv) > 3 else 40000
    lang = sys.argv[4] if len(sys.argv) > 4 else "french"
    fixed = {}
    if len(sys.argv) > 5 and sys.argv[5]:
        for kv in sys.argv[5].split(","):
            a, b = kv.split("=")
            fixed[a.upper()] = b.upper()
    D = load_dict(lang)
    import ngram_scoring as ng
    m = F.model(lang)
    sc = m.scores
    words = [F.strip_accents(w).upper() for w in re.findall(r"[A-Za-zÀ-ÿ]+", ct)]
    syms = sorted(set("".join(words)))
    idx = {c: i for i, c in enumerate(syms)}
    wcodes = [[idx[c] for c in w] for w in words]

    def score(key):
        tot = 0.0
        allp = []
        for wc in wcodes:
            p = "".join(A[key[c]] for c in wc)
            allp.append(p)
            r = D.get(p)
            if r is not None:
                tot += 6.0 * len(p) - 1.2 * math.log(r + 10)
            else:
                tot -= 2.0 * len(p)
        codes = ng.text_to_codes("".join(allp))
        if len(codes) >= 5:
            tot += 0.06 * ng.ngram_total(codes, sc, 5)
        return tot, allp

    best_all = []
    rnd = random.Random(1)
    free = [i for i, c in enumerate(syms) if c not in fixed]
    for r in range(restarts):
        letters = list(range(26))
        rnd.shuffle(letters)
        key = letters[:len(syms)]
        for c, p in fixed.items():
            if c in idx:
                pi = A.index(p)
                if pi in key:
                    key[key.index(pi)] = key[idx[c]]
                key[idx[c]] = pi
        cur, _ = score(key)
        best, bestk = cur, key[:]
        T0 = 8.0
        for it in range(iters):
            T = T0 * (1 - it / iters) + 0.05
            k2 = key[:]
            i = rnd.choice(free)
            if rnd.random() < 0.5:
                j = rnd.choice(free)
                k2[i], k2[j] = k2[j], k2[i]
            else:
                used = set(k2)
                cand = [x for x in range(26) if x not in used]
                if not cand:
                    continue
                k2[i] = rnd.choice(cand)
            s2, _ = score(k2)
            if s2 >= cur or rnd.random() < math.exp((s2 - cur) / T):
                key, cur = k2, s2
                if cur > best:
                    best, bestk = cur, key[:]
        s, p = score(bestk)
        best_all.append((s, bestk, p))
    best_all.sort(key=lambda x: -x[0])
    for s, k, p in best_all[:5]:
        print(round(s, 1), " ".join(p))
        print("   ", " ".join(f"{c.lower()}={A[k[idx[c]]]}" for c in syms))


if __name__ == "__main__":
    main()
