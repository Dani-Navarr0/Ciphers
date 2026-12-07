"""For uncertain tokens: list French/English corpus words that (a) start with the reversed token
(reversed abbreviation), (b) start with the token (clear abbreviation), (c) are anagrams of it.
Ranked by corpus frequency."""
import collections
import os
import re
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

counts = collections.Counter()
for lang in ("French", "English"):
    text = open(os.path.join(F.NORM, f"{lang} normalization.txt"), encoding="utf-8", errors="replace").read()
    for w in re.findall(r"[A-Za-z\u00C0-\u00FF]+", text):
        counts[(lang, F.strip_accents(w).upper())] += 1

for tok in sys.argv[1:]:
    t = F.strip_accents(tok).upper()
    r = t[::-1]
    for lang in ("French", "English"):
        exact = [(w, n) for (l, w), n in counts.items() if l == lang and w in (t, r)]
        pre_r = sorted([(n, w) for (l, w), n in counts.items() if l == lang and w.startswith(r) and n >= 3], reverse=True)[:8]
        pre_t = sorted([(n, w) for (l, w), n in counts.items() if l == lang and w.startswith(t) and n >= 3], reverse=True)[:8]
        ana = sorted([(n, w) for (l, w), n in counts.items() if l == lang and sorted(w) == sorted(t) and n >= 2], reverse=True)[:6]
        print(f"{tok} [{lang}] exact={exact} | rev-prefix {r}: {[w for n, w in pre_r]} | prefix: {[w for n, w in pre_t]} | anagram: {[w for n, w in ana]}")
