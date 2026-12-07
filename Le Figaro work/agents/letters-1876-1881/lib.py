import sys, re
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"


def caesar(word, shift, alpha=A25):
    """plain = cipher + shift on alpha (letters not in alpha kept, marked lower)."""
    out = []
    for c in word.upper():
        if c in alpha:
            out.append(alpha[(alpha.index(c) + shift) % len(alpha)])
        else:
            out.append(c.lower())
    return "".join(out)


def atbash(word, alpha=A25):
    out = []
    for c in word.upper():
        if c in alpha:
            out.append(alpha[len(alpha) - 1 - alpha.index(c)])
        else:
            out.append(c.lower())
    return "".join(out)


def vig(word, key, alpha=A25, sign=-1, beaufort=False, start=0):
    """plain = cipher + sign*k (Vigenere decrypt sign=-1); beaufort: plain = k - cipher."""
    out = []
    i = start
    n = len(alpha)
    for c in word.upper():
        if c in alpha:
            k = key[i % len(key)]
            x = alpha.index(c)
            if beaufort:
                out.append(alpha[(k - x) % n])
            else:
                out.append(alpha[(x + sign * k) % n])
            i += 1
        else:
            out.append(c.lower())
    return "".join(out)


def toks(ct):
    return re.findall(r"[A-Za-zÀ-ÿ0-9']+", ct)
