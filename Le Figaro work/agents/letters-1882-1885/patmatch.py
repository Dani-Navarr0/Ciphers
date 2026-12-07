"""List dictionary words matching the letter pattern of each cipher word.
python patmatch.py "words" [lang] [max]"""
import sys, re
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
from wsolve import load_dict


def pat(w):
    m = {}
    return tuple(m.setdefault(c, len(m)) for c in w)


lang = sys.argv[2] if len(sys.argv) > 2 else "french"
mx = int(sys.argv[3]) if len(sys.argv) > 3 else 25
D = load_dict(lang, 200000)
by = {}
for w, r in D.items():
    by.setdefault(pat(w), []).append((r, w))
for w in re.findall(r"[A-Za-z]+", sys.argv[1]):
    L = sorted(by.get(pat(w.upper()), []))
    print(w, len(L), " ".join(x for _, x in L[:mx]))
