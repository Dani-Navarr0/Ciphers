"""Skeptic check 5: is the claimed key a keyword alphabet? Hypothesis: under the cipher alphabet a..z (26) or
a..z without w (25) the writer wrote dedup(phrase) + the remaining letters in alphabetical order (plain row).
DFS over French words (each word must add >= 1 new letter); report phrases whose completed alphabet agrees with
all 17 claimed key letters. python v5_keyword.py NWORDS MAXRESULTS"""
import sys, unicodedata

def strip(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")

KEY = dict(a="S", b="P", d="I", e="N", g="T", h="R", i="O", j="U", k="V", l="E", n="C", p="M", r="A", s="L", t="D", v="G", x="J")
NW, MAXR = int(sys.argv[1]), int(sys.argv[2])
raw = [strip(w.strip()).upper() for w in open(r"C:\Users\daniel.navarro\Documents\Cipher-Cracker-Toolkit-CCT-\Dictionaries\french.txt", encoding="utf-8")]
words, seen = [], set()
for w in raw:
    if w.isalpha() and w not in seen:
        seen.add(w); words.append(w)
    if len(words) >= NW:
        break
for alpha_name, calpha, palpha in (("26", "abcdefghijklmnopqrstuvwxyz", "ABCDEFGHIJKLMNOPQRSTUVWXYZ"),
                                   ("25 no W", "abcdefghijklmnopqrstuvxyz", "ABCDEFGHIJKLMNOPQRSTUVXYZ")):
    want = [KEY.get(c) for c in calpha]          # known plain letter per position or None
    known = set(KEY.values())
    results = []

    def ok_prefix(seq):
        for i, ch in enumerate(seq):
            if i >= len(want) or ch not in palpha:
                return False
            if want[i] is not None and want[i] != ch:
                return False
            if want[i] is None and ch in known:
                return False
        return True

    def complete(seq):
        rest = [c for c in palpha if c not in seq]
        return ok_prefix(seq + rest)

    def dfs(seq, phrase, depth):
        if len(results) >= MAXR:
            return
        if complete(seq) and len(seq) >= 12:
            results.append(" ".join(phrase)); print(alpha_name, " ".join(phrase), "".join(seq), flush=True)
        if depth == 0:
            return
        for w in words:
            new = list(seq)
            for ch in w:
                if ch not in new:
                    new.append(ch)
            if len(new) == len(seq):
                continue
            if ok_prefix(new):
                dfs(new, phrase + [w], depth - 1)

    pre = list("SPHINXTROUVE")
    dfs(pre, ["SPHINX TROUVE"], int(sys.argv[3]))
    print("alphabet", alpha_name, ":", len(results), "phrases")
    for r in results[:MAXR]:
        print("   ", r)
