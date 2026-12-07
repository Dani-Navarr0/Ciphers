import sys, unicodedata
def strip(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")
words = [strip(w.strip()).upper() for w in open(r"C:\Users\daniel.navarro\Documents\Cipher-Cracker-Toolkit-CCT-\Dictionaries\french.txt", encoding="utf-8", errors="replace")]
rank = {}
for i, w in enumerate(words):
    rank.setdefault(w, i)

def pattern(w):
    m = {}
    return tuple(m.setdefault(c, len(m)) for c in w)

def matches(cw):
    p = pattern(cw)
    return sorted((w for w in rank if len(w) == len(cw) and pattern(w) == p), key=lambda w: rank[w])

if __name__ == "__main__":
    for cw in sys.argv[1:]:
        ms = matches(cw.lower())
        print(cw, len(ms), " ".join(ms[:60]))
