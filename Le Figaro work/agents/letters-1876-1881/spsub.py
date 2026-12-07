"""Simple substitution annealer that scores WITH word breaks (CCT space-aware 5-gram models).
python spsub.py REF [lang] [restarts] [steps]   (REF from enc.ENC, or a literal text with --text)
Also importable: solve_spaced(text, lang, restarts, steps, fixed={}) -> list of (score, key, plain)."""
import gzip, sys, math, random
import numpy as np
from lib import *

SP = r"C:\Users\daniel.navarro\Documents\Cipher-Cracker-Toolkit-CCT-\N-grams\Spaces"
FILES = {"french": SP + r"\French\5-grams_french+spaces_jarlve_wortschatz_v1.gz",
         "english": SP + r"\English\5-grams_english+spaces_jarlve_reddit_v1912.gz",
         "italian": SP + r"\Italian\5-grams_italian+spaces_jarlve_wortschatz_v1.gz",
         "spanish": SP + r"\Spanish\5-grams_spanish+spaces_jarlve_wortschatz_v1.gz",
         "german": SP + r"\German\5-grams_german+spaces_jarlve_wortschatz_v1.gz",
         "romanian": SP + r"\Romanian\5-grams_romanian+spaces_jarlve_wortschatz_v1.gz",
         "latin": None}
_T = {}
POW = np.array([27 ** 4, 27 ** 3, 27 ** 2, 27, 1], dtype=np.int64)


def table(lang):
    if lang not in _T:
        _T[lang] = np.frombuffer(gzip.open(FILES[lang], "rb").read(), dtype=np.uint8).astype(np.int32)
    return _T[lang]


def encode(text):
    out = [26]
    for c in strip_acc(text).upper():
        if "A" <= c <= "Z":
            out.append(ord(c) - 65)
        elif out[-1] != 26:
            out.append(26)
    if out[-1] != 26:
        out.append(26)
    return np.array(out, dtype=np.int64)


def strip_acc(s):
    return F.strip_accents(s)


def windows(codes):
    n = len(codes) - 4
    return np.stack([codes[i:i + n] for i in range(5)], axis=1)


def decode(codes, key):
    return "".join(" " if c == 26 else chr(65 + key[c]) for c in codes).strip()


def solve_spaced(text, lang="french", restarts=8, steps=60000, fixed=None, seed=1, used=None):
    T = table(lang)
    codes = encode(text)
    W = windows(codes)
    nwin = len(W)
    present = sorted(set(int(c) for c in codes if c != 26))
    fixed = fixed or {}
    rng = random.Random(seed)
    results = []
    for r in range(restarts):
        key = list(range(26))
        rng.shuffle(key)
        for c, p in fixed.items():
            j = key.index(p)
            key[j], key[c] = key[c], key[j]
        key.append(26)
        k = np.array(key)
        cur = T[(k[W] * POW).sum(1)].sum()
        best, bestk = cur, k.copy()
        temp0 = 12.0
        free = [c for c in present if c not in fixed]
        allc = [c for c in range(26) if c not in fixed]
        for s in range(steps):
            temp = temp0 * (1 - s / steps) + 0.2
            a = rng.choice(free)
            b = rng.choice(allc)
            if a == b:
                continue
            k[a], k[b] = k[b], k[a]
            new = T[(k[W] * POW).sum(1)].sum()
            if new >= cur or rng.random() < math.exp((new - cur) / temp):
                cur = new
                if cur > best:
                    best, bestk = cur, k.copy()
            else:
                k[a], k[b] = k[b], k[a]
        results.append((best / nwin, bestk, decode(codes, bestk)))
    results.sort(key=lambda x: -x[0])
    return results


def keystr(k, text):
    present = sorted(set(c for c in strip_acc(text).upper() if "A" <= c <= "Z"))
    return " ".join(f"{c.lower()}={chr(65 + k[ord(c) - 65])}" for c in present)


if __name__ == "__main__":
    from enc import ENC
    ref = sys.argv[1]
    lang = sys.argv[2] if len(sys.argv) > 2 else "french"
    restarts = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    steps = int(sys.argv[4]) if len(sys.argv) > 4 else 60000
    text = ENC.get(ref, ref)
    res = solve_spaced(text, lang, restarts, steps)
    for sc, k, p in res[:5]:
        print(f"{sc:.1f}  {p}")
        print("      ", keystr(k, text))
