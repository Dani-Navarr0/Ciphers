"""Sweep escape-digit sets (straddling-checkerboard parses), run the CCT annealer on each, print fitness."""
import sys, itertools, time
from common import *
lang = sys.argv[1] if len(sys.argv) > 1 else "french"
maxv = int(sys.argv[2]) if len(sys.argv) > 2 else 8
toks_by_ad = [(r, [w.replace("?", "")[::-1] for w in t]) for r, t in ad_tokens()]


def parse(w, E):
    out, i = [], 0
    while i < len(w):
        if w[i] in E and i + 1 < len(w):
            out.append(w[i:i + 2]); i += 2
        else:
            out.append(w[i]); i += 1
    return out

LET = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
for k in (1, 2, 3):
    for E in itertools.combinations("0123456789", k):
        E = "".join(E)
        v = sum(1 for _, t in toks_by_ad for w in t if parse(w, E)[-1] in E)
        if v > maxv:
            continue
        syms = {}
        texts = []
        for r, t in toks_by_ad:
            ws = [parse(w, E) for w in t]
            for w in ws:
                for s in w:
                    syms.setdefault(s, len(syms))
            texts.append(ws)
        if len(syms) > 26:
            homo = True
        else:
            homo = False
        lab = {s: LET[i] for s, i in syms.items()}
        lt = [" ".join("".join(lab[s] for s in w) for w in ws) for ws in texts]
        best = F.solve(lt, language=lang, homophonic=homo, passes=2, steps=300000, letters_only=not homo,
                       case_sensitive=homo)
        fit, key, plains, alph = best[0]
        out = []
        for ws, pl in zip(texts[:3], plains[:3]):
            o, kk = [], 0
            for w in ws:
                o.append(pl[kk:kk + len(w)].lower()); kk += len(w)
            out.append(" ".join(o))
        print(E, "viol", v, "nsym", len(syms), "fit", round(fit, 1), "|", " / ".join(out), flush=True)
