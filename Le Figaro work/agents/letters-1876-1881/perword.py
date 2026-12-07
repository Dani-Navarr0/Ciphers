"""For each cipher word list every Caesar shift / Atbash+shift (25/26 letters) giving a dictionary word."""
import sys
from lib import *
from enc import ENC

refs = sys.argv[1:] or list(ENC)
for ref in refs:
    print("==", ref)
    for w in ENC[ref].split():
        hits = []
        for alpha in (A26, A25):
            n = len(alpha)
            for s in range(n):
                c = caesar(w, s, alpha)
                if F.is_word(c) and len(c) > 1:
                    hits.append(f"c{n}{s:+d}:{c}")
                a = "".join(alpha[(n - 1 - alpha.index(ch) + s) % n] if ch in alpha else "?" for ch in w.upper())
                if F.is_word(a) and len(a) > 1:
                    hits.append(f"a{n}{s:+d}:{a}")
                if len(w) > 2 and F.is_word(c[::-1]):
                    hits.append(f"rc{n}{s:+d}:{c[::-1]}")
        print(f"  {w:14s} {' '.join(sorted(set(hits)))}")
