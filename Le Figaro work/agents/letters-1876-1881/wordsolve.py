"""Word-pattern backtracking for simple substitution with word breaks.
python wordsolve.py "cipher words ..." [max_unknown] [lang]
Words list = French (or English) normalization corpus words + figlib words; scored by corpus frequency."""
import sys, re, math
from collections import Counter
from lib import *

NORM = r"C:\Users\daniel.navarro\Documents\Cipher-Cracker-Toolkit-CCT-\N-grams\N-gram normalization"


def wordfreq(lang="French"):
    text = open(NORM + f"\\{lang} normalization.txt", encoding="utf-8", errors="replace").read()
    c = Counter(re.findall(r"[A-Z]+", F.strip_accents(text).upper()))
    return c


def pat(w):
    m = {}
    return tuple(m.setdefault(ch, len(m)) for ch in w)


def run(cwords, max_unknown=1, lang="French", top=15, fixed=None):
    freq = wordfreq(lang)
    for w in F.words():
        freq.setdefault(w, 1)
    bypat = {}
    for w, n in freq.items():
        if len(w) == 1 and w not in ("A", "Y", "O"):
            continue
        bypat.setdefault(pat(w), []).append((w, n))
    cw = [w.upper() for w in cwords]
    cands = []
    for w in cw:
        lst = sorted(bypat.get(pat(w), []), key=lambda x: -x[1])
        cands.append(lst)
    order = sorted(range(len(cw)), key=lambda i: (len(cands[i]) if cands[i] else 10**9) / (len(cw[i]) ** 2))
    results = []

    def rec(k, c2p, p2c, unk, score, assign):
        if k == len(order):
            results.append((score, dict(assign), dict(c2p)))
            return
        i = order[k]
        w = cw[i]
        for pw, n in cands[i]:
            ok = True
            new = []
            for a, b in zip(w, pw):
                if a in c2p:
                    if c2p[a] != b:
                        ok = False
                        break
                elif b in p2c:
                    ok = False
                    break
                else:
                    c2p[a] = b
                    p2c[b] = a
                    new.append(a)
            if ok:
                assign[i] = pw
                rec(k + 1, c2p, p2c, unk, score + math.log(n + 1), assign)
                del assign[i]
            for a in new:
                del p2c[c2p[a]]
                del c2p[a]
            if len(results) > 200000:
                return
        if unk < max_unknown:
            assign[i] = "?" * len(w)
            rec(k + 1, c2p, p2c, unk + 1, score - 8, assign)
            del assign[i]

    c2p, p2c = {}, {}
    for a, b in (fixed or {}).items():
        c2p[a] = b
        p2c[b] = a
    rec(0, c2p, p2c, 0, 0.0, {})
    results.sort(key=lambda r: -r[0])
    seen = set()
    out = []
    for sc, assign, c2p in results:
        s = " ".join(assign[i] if assign[i][0] != "?" else
                     "".join(c2p.get(ch, "?").lower() if ch in c2p else "?" for ch in cw[i])
                     for i in range(len(cw)))
        if s in seen:
            continue
        seen.add(s)
        out.append((sc, s))
        if len(out) >= top:
            break
    return out, len(results)


if __name__ == "__main__":
    words = sys.argv[1].split()
    mu = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    lang = sys.argv[3] if len(sys.argv) > 3 else "French"
    out, n = run(words, mu, lang)
    print("solutions:", n)
    for sc, s in out:
        print(f"{sc:7.1f}  {s}")
