"""Simple-substitution annealer scored with the CCT French(+spaces) 5-gram model, keeping word breaks.
python spsolve.py "cipher words" [restarts] [iters] [lang french|english] [fixed a=E,...] [dictweight]"""
import sys, re, math, random, gzip
import numpy as np
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

SP = r"C:\Users\daniel.navarro\Documents\Cipher-Cracker-Toolkit-CCT-\N-grams\Spaces"
A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def load(lang):
    fn = {"french": SP + r"\French\5-grams_french+spaces_jarlve_wortschatz_v1.gz",
          "english": SP + r"\English\5-grams_english+spaces_jarlve_reddit_v1912.gz"}[lang]
    return np.frombuffer(gzip.open(fn, "rb").read(), dtype=np.uint8).astype(np.float32)


def main():
    ct = sys.argv[1]
    restarts = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    iters = int(sys.argv[3]) if len(sys.argv) > 3 else 30000
    lang = sys.argv[4] if len(sys.argv) > 4 else "french"
    fixed = {}
    if len(sys.argv) > 5 and sys.argv[5]:
        for kv in sys.argv[5].split(","):
            a, b = kv.split("=")
            fixed[a.upper()] = b.upper()
    dw = float(sys.argv[6]) if len(sys.argv) > 6 else 0.0
    T = load(lang)
    from wsolve import load_dict
    D = load_dict(lang, 60000) if dw else {}
    words = [F.strip_accents(w).upper() for w in re.findall(r"[A-Za-zÀ-ÿ]+", ct)]
    syms = sorted(set("".join(words)))
    idx = {c: i for i, c in enumerate(syms)}
    seq = [26]
    for w in words:
        seq += [idx[c] + 100 for c in w] + [26]
    seq = np.array(seq)
    is_sym = seq >= 100
    symidx = np.where(is_sym, seq - 100, 0)

    def score(key):
        k = np.array(key)
        codes = np.where(is_sym, k[symidx], 26)
        i5 = ((((codes[:-4] * 27 + codes[1:-3]) * 27 + codes[2:-2]) * 27 + codes[3:-1]) * 27 + codes[4:])
        s = float(T[i5].sum())
        if dw:
            p = "".join(A[x] if x < 26 else " " for x in codes).split()
            for w in p:
                r = D.get(w)
                if r is not None and len(w) > 2:
                    s += dw * (len(w) - 2)
        return s

    rnd = random.Random(7)
    free = [i for i, c in enumerate(syms) if c not in fixed]
    results = []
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
        cur = score(key)
        best, bk = cur, key[:]
        for it in range(iters):
            t = 25.0 * (1 - it / iters) + 0.5
            k2 = key[:]
            i = rnd.choice(free)
            if rnd.random() < 0.5:
                j = rnd.choice(free)
                k2[i], k2[j] = k2[j], k2[i]
            else:
                used = set(k2)
                k2[i] = rnd.choice([x for x in range(26) if x not in used] or [k2[i]])
            s2 = score(k2)
            if s2 >= cur or rnd.random() < math.exp((s2 - cur) / t):
                key, cur = k2, s2
                if cur > best:
                    best, bk = cur, key[:]
        plain = " ".join("".join(A[bk[idx[c]]] for c in w) for w in words)
        results.append((best / len(seq), plain, " ".join(f"{c.lower()}={A[bk[idx[c]]]}" for c in syms)))
    results.sort(key=lambda x: -x[0])
    for s, p, k in results:
        print(round(s, 1), p)
        print("    ", k)


if __name__ == "__main__":
    main()
