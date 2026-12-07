"""Helpers for the Le Figaro work: corpus access, French/English word checks and n-gram
scores, and the CCT C substitution engine (simple or homophonic, several ads sharing one key).

Use with C:\\Python314\\python.exe (numpy available). Example:

    import sys; sys.path.insert(0, r"<repo>\\Le Figaro work")   # this folder
    import figlib as F
    ads = F.ads(["18790917-LC15", "18790924-LC15"])          # dicts: ref, date, ct, file, ymd
    texts = [F.cipher_part(a["ct"], drop_heading=True) for a in ads]
    best = F.solve(texts, language="french", homophonic=False, passes=4, steps=1_000_000)
    for fit, key, plains, alphabet in best[:2]:
        print(fit, F.key_table(alphabet, key)); print(*plains, sep="\\n")
"""
import json
import os
import random
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
# This folder lives at <Ciphers repo>/Le Figaro work. The CCT clone is looked for next to the Ciphers repo
# (set CCT_DIR to override; set CIPHERS_REPO to override the repo).
REPO = os.environ.get("CIPHERS_REPO", os.path.dirname(HERE))
CCT = os.environ.get("CCT_DIR", os.path.join(os.path.dirname(REPO), "Cipher-Cracker-Toolkit-CCT-"))
UNSOLVED = os.path.join(REPO, "Le Figaro Unsolved")
IMAGES = os.path.join(UNSOLVED, "images")
NORM = os.path.join(CCT, "N-grams", "N-gram normalization")
sys.path.insert(0, os.path.join(CCT, "scripts"))

ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
_corpus = None
_words = None
_models = {}


def strip_accents(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def corpus():
    global _corpus
    if _corpus is None:
        _corpus = json.load(open(os.path.join(HERE, "corpus.json"), encoding="utf-8"))
    return _corpus


def ads(refs):
    by = {r["ref"]: r for r in corpus()}
    return [by[x] for x in refs]


def image_path(ref):
    return os.path.join(IMAGES, ref + ".jpg")


def words():
    """Set of upper-case accent-free words seen at least twice in the CCT French + English corpora."""
    global _words
    if _words is None:
        counts = {}
        for lang in ("French", "English"):
            text = open(os.path.join(NORM, f"{lang} normalization.txt"), encoding="utf-8", errors="replace").read()
            for w in re.findall(r"[A-Za-z]+", strip_accents(text).upper()):
                counts[w] = counts.get(w, 0) + 1
        _words = {w for w, n in counts.items() if n >= 2} | {"A", "Y", "O"}
    return _words


def is_word(w):
    return strip_accents(w).upper() in words()


def model(language="french", size=5):
    """CCT n-gram model (log-scores, AZdecrypt format) for a language."""
    key = (language, size)
    if key not in _models:
        import ngram_scoring as ng
        ng.set_language(language.capitalize())
        _models[key] = ng.load_ngram_scores(ng.default_ngram_path(size))
    return _models[key]


def score(text, language="french"):
    """Mean n-gram log score per letter of an A-Z text (higher = more like the language).
    Measured: French sentence ~95, random letters ~11 (5-gram model, byte log-scores 0-255)."""
    import ngram_scoring as ng
    m = model(language)
    codes = ng.text_to_codes(strip_accents(text).upper())
    n = m.size if hasattr(m, "size") else 5
    if len(codes) < n:
        return 0.0
    return ng.ngram_total(codes, m.scores, n) / (len(codes) - n + 1)


def cipher_part(ct, drop_heading=False):
    """The ciphertext with an optional leading heading (e.g. 'L. C. 15. —') removed."""
    if drop_heading:
        ct = re.sub(r"^\s*[^—]{0,25}—\s*", "", ct, count=1) if "—" in ct[:30] else ct
    return ct


def solve(texts, language="french", homophonic=False, passes=4, steps=1_000_000, digits="auto",
          case_sensitive=False, ignore="", weight=None, seed=0, letters_only=False):
    """Simple/homophonic substitution on several ciphertexts with one key, CCT C engine.
    Each text is tokenized by CCT symbols.py (digits/letters/signs/numbers; spaces and
    punctuation are not symbols). Returns [(fitness, key, plaintexts, alphabet)] best first;
    key[s] = plaintext letter index of cipher symbol alphabet[s]."""
    import simulated_annealing as sa
    tokens = sa.prepare(texts, digits=digits, case_sensitive=case_sensitive, ignore=ignore,
                        letters_only=letters_only)
    m = model(language)
    out = []
    for p in range(passes):
        fit, key = sa.solve(tokens, m, homophonic, steps, 20.0, weight, seed + p)
        out.append((fit, key, sa.decrypt(tokens, key), tokens[0].alphabet))
    out.sort(key=lambda r: -r[0])
    return out


def tokens(texts, **kw):
    import simulated_annealing as sa
    return sa.prepare(texts, **kw)


def key_table(alphabet, key):
    import simulated_annealing as sa
    return sa.format_key(alphabet, key)


def lay_over(texts, plains, **kw):
    """Each ciphertext with its decryption laid over the symbols (keeps spaces/punctuation)."""
    toks = tokens(texts, **kw)
    return [t.lay_over(p) for t, p in zip(toks, plains)]
