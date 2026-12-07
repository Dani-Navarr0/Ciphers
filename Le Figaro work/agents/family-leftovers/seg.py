"""Word segmentation helper: French (and English) frequency word lists from the CCT Dictionaries.
cost(word) = log(rank + 20); unknown chunks cost a high penalty per letter.
segment(text) -> (cost per letter, list of words)."""
import math
import os

DICT = r"C:\Users\daniel.navarro\Documents\Cipher-Cracker-Toolkit-CCT-\Dictionaries"
_lex = {}


def lexicon(lang="french", maxrank=60000):
    if lang not in _lex:
        d = {}
        with open(os.path.join(DICT, lang + ".txt"), encoding="utf-8", errors="replace") as f:
            for i, w in enumerate(f):
                w = w.strip().upper()
                if not w or not w.isalpha():
                    continue
                if i > maxrank:
                    break
                if w not in d:
                    d[w] = math.log(i + 20)
        # a few telegraphic / old forms
        for w in ("T", "J", "M", "L", "D", "S", "N", "C", "QU"):
            d.setdefault(w, 9.0)
        _lex[lang] = d
    return _lex[lang]


def segment(text, lang="french", unk=4.5, maxlen=20):
    lex = lexicon(lang)
    n = len(text)
    best = [0.0] + [1e18] * n
    back = [0] * (n + 1)
    for i in range(1, n + 1):
        for j in range(max(0, i - maxlen), i):
            w = text[j:i]
            c = lex.get(w)
            if c is None:
                c = 14.0 + unk * len(w)  # unknown chunk
            v = best[j] + c
            if v < best[i]:
                best[i] = v
                back[i] = j
    words = []
    i = n
    while i > 0:
        j = back[i]
        words.append(text[j:i])
        i = j
    words.reverse()
    return best[n] / max(1, n), words


def unknown_letters(words, lang="french"):
    lex = lexicon(lang)
    return sum(len(w) for w in words if w not in lex)
