"""Cheap screens over every unsolved Le Figaro ad.

For each ad and each transform, count the cipher-looking tokens that become dictionary words
(French + English, from the CCT normalization corpora). Transforms: word reversal, Caesar on the
26- and 25-letter (no W) alphabets, Atbash, numbers as alphabet positions with any offset (both
directions, 26/25 letters), and the keys of the 18 solved families.

python -I screen.py   (writes screen_hits.tsv next to this file)"""
import json
import os
import re
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
_REPO = os.environ.get("CIPHERS_REPO", os.path.dirname(HERE))
NORM = os.path.join(os.environ.get("CCT_DIR", os.path.join(os.path.dirname(_REPO), "Cipher-Cracker-Toolkit-CCT-")),
                    "N-grams", "N-gram normalization")


def strip_accents(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def load_words():
    words = {}
    for lang in ("French", "English"):
        text = open(os.path.join(NORM, f"{lang} normalization.txt"), encoding="utf-8", errors="replace").read()
        for w in re.findall(r"[A-Za-z]+", strip_accents(text).upper()):
            words[w] = words.get(w, 0) + 1
    # keep words seen at least twice (cuts typos) plus all 1-2 letter French function words
    keep = {w for w, n in words.items() if n >= 2 and len(w) >= 2}
    keep |= {"A", "Y", "O"}
    return keep


WORDS = load_words()
ALPHA26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ALPHA25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"  # no W

SOLVED_KEYS = {
    "one writer": dict(zip(ALPHA26, "7 1 3 4 6 2 a m 5 n d 0 8 c r b s e t f p j h l g k".split())),
    "47/2F": dict(zip(ALPHA26, "4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q".split())),
    "Berthe": dict(zip("ABCDEFGHIJLMNOPQRSTUVYZ", "l k n f h j o p q e x u g i v y c d b s r t z".split())),
    "MI": dict(zip(ALPHA26, "r q p o n m l k j i h g f e d c b 9 8 7 6 5 4 3 2 1".split())),
    "Louis": dict(zip("ABCDEFGHIJKLMNOPQRSTUVWZ", "o 9 8 7 6 5 4 3 2 1 0 m l k j i h g f e d c b q".split())),
    "Lili": dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXY", "1 c d e 2 g h i 3 k l m n 0 4 q r s t u 5 w x y z".split())),
    "222": dict(zip(ALPHA26, "1 a b c 2 e f g 3 i j k l m 4 o p q r s 5 u v w x y".split())),
    "B.": {**{c: c.lower() for c in ALPHA26}, **dict(zip("LMNRSAEIOU", "1234567890"))},
    "LRG79": {**{c: c.lower() for c in ALPHA26}, **dict(zip("LTISANEROU", "0123456789"))},
    "LRG82": {**{c: c.lower() for c in ALPHA26}, **dict(zip("LTISANERUO", "0123456789"))},
}


def inverse(key):
    inv = {}
    for plain, cipher in key.items():
        inv.setdefault(cipher.lower(), plain)
    return inv


def sub_decoder(key):
    inv = inverse(key)
    single = {k: v for k, v in inv.items() if len(k) == 1}

    def dec(tok):
        out = []
        for ch in tok.lower():
            if ch not in single:
                return None
            out.append(single[ch])
        return "".join(out)
    return dec


def caesar(alpha, shift):
    def dec(tok):
        out = []
        for ch in strip_accents(tok).upper():
            if ch not in alpha:
                return None
            out.append(alpha[(alpha.index(ch) - shift) % len(alpha)])
        return "".join(out)
    return dec


def atbash(alpha):
    def dec(tok):
        out = []
        for ch in strip_accents(tok).upper():
            if ch not in alpha:
                return None
            out.append(alpha[len(alpha) - 1 - alpha.index(ch)])
        return "".join(out)
    return dec


def reverse_word(tok):
    t = strip_accents(tok).upper()
    return t[::-1] if t.isalpha() else None


def letter_tokens(ct):
    """Alphanumeric tokens (letters and/or digits), split on everything else."""
    return re.findall(r"[0-9A-Za-zÀ-ÿ]+", ct)


def number_words(ct):
    """Words written as numbers joined by '.' or ',' (e.g. 24.3.9.1), and lone numbers."""
    out = []
    for m in re.finditer(r"\d+(?:[.,]\s?\d+)*", ct):
        nums = [int(x) for x in re.split(r"[.,]\s?", m.group(0)) if x]
        out.append(nums)
    return out


def num_decoder(alpha, offset, descending):
    def dec(nums):
        out = []
        for n in nums:
            i = n - offset
            if descending:
                i = len(alpha) - 1 - i
            if not 0 <= i < len(alpha):
                return None
            out.append(alpha[i])
        return "".join(out)
    return dec


def in_dict(w):
    return w is not None and len(w) >= 2 and w in WORDS


def main():
    rows = json.load(open(os.path.join(HERE, "corpus.json"), encoding="utf-8"))
    transforms = [("reverse words", reverse_word)]
    for name, alpha in (("26", ALPHA26), ("25noW", ALPHA25)):
        for s in range(1, len(alpha)):
            transforms.append((f"caesar{name} -{s}", caesar(alpha, s)))
        transforms.append((f"atbash{name}", atbash(alpha)))
    for name, key in SOLVED_KEYS.items():
        transforms.append((f"key {name}", sub_decoder(key)))
    num_transforms = []
    for name, alpha in (("26", ALPHA26), ("25noW", ALPHA25)):
        for off in range(-5, 30):
            for desc in (False, True):
                num_transforms.append((f"num{name} A={off + 1 if not desc else 'rev'}{'' if not desc else off}",
                                       num_decoder(alpha, off + 1, desc)))
    hits = []
    for r in rows:
        toks = [t for t in letter_tokens(r["ct"]) if len(t) >= 2]
        base = {t for t in toks if in_dict(strip_accents(t).upper())}
        cand = [t for t in toks if t not in base]
        best = []
        for name, f in transforms:
            got = [(t, f(t)) for t in cand]
            good = [(t, w) for t, w in got if in_dict(w) and len(w) >= 3]
            if len(good) >= 2 or (len(good) == 1 and len(good[0][1]) >= 5):
                best.append((len(good), sum(len(w) for _, w in good), name, good[:8]))
        nw = [n for n in number_words(r["ct"]) if len(n) >= 2]
        for name, f in num_transforms:
            got = [f(n) for n in nw]
            good = [w for w in got if in_dict(w) and len(w) >= 3]
            if len(good) >= 2:
                best.append((len(good), sum(len(w) for w in good), name, good[:8]))
        best.sort(key=lambda b: (-b[1], -b[0]))
        for b in best[:3]:
            hits.append((r["ref"], b[0], b[1], b[2], " ".join(f"{x}" for x in b[3]), r["ct"][:120].replace("\n", " ")))
    hits.sort(key=lambda h: -h[2])
    with open(os.path.join(HERE, "screen_hits.tsv"), "w", encoding="utf-8") as f:
        for h in hits:
            f.write("\t".join(str(x) for x in h) + "\n")
    print(len(WORDS), "dictionary words;", len(hits), "hits written")


main()
