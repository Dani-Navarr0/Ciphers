"""Word-pattern search in the figlib word set: python pattern.py word [word ...]"""
import sys
from lib import *


def pat(w):
    m = {}
    return tuple(m.setdefault(c, len(m)) for c in w.upper())


W = F.words()
for w in sys.argv[1:]:
    p = pat(w)
    hits = sorted(x for x in W if len(x) == len(w) and pat(x) == p)
    print(w, len(hits), " ".join(hits[:80]))
