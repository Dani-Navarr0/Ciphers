"""Exploratory: free substitution (one key) on the two A B M digit ads, forward and reversed.
Only to see whether anything French emerges; a free key on 44 symbols cannot be accepted as proof."""
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

a = "3an1821d10x42172u6329"
b = "n4r1umea18s8n861a61803y"
for label, texts in (("fwd both", [a, b]), ("rev both", [a[::-1], b[::-1]]), ("fwd 1883", [b]), ("rev 1883", [b[::-1]])):
    for lang in ("french", "english"):
        res = F.solve(texts, language=lang, homophonic=False, passes=3, steps=300_000)
        for fit, key, plains, alpha in res[:2]:
            print(label, lang, round(fit, 1), plains)
