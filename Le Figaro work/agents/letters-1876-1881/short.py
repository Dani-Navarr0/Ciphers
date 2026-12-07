"""All Caesar shifts / Atbash-with-shift on 25 and 26 letters for short words, forward and reversed."""
import sys
from lib import *

for w in sys.argv[1:]:
    print("==", w)
    for alpha in (A26, A25):
        n = len(alpha)
        for s in range(n):
            c = caesar(w, s, alpha)
            a = "".join(alpha[(n - 1 - alpha.index(ch) + s) % n] if ch in alpha else "?" for ch in w.upper())
            for name, x in ((f"caesar{n}+{s}", c), (f"atb{n}+{s}", a)):
                flag = "*" if F.is_word(x) or F.is_word(x[::-1]) else " "
                print(f" {flag} {name:12s} {x} {x[::-1]}")
