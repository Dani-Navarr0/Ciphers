"""Like wild.py / vigword.py but on the 25-letter alphabet without W (and 24 without J,W): shifts, reversed,
and the solved-family Vigenere keys CEAD / ECAD / CD (restart per word or per ad), digits = wildcards."""
import itertools
import sys
from collections import defaultdict
from common import FAM, load_words

W = load_words()
bylen = defaultdict(list)
for w in W:
    bylen[len(w)].append(w)
ALPHAS = {"25": "ABCDEFGHIJKLMNOPQRSTUVXYZ", "24": "ABCDEFGHIKLMNOPQRSTUVXYZ"}


def match(s, t):
    out = []
    for w in bylen[len(t)]:
        dm = {}
        ok = True
        for c, y in zip(s, w):
            if c.isdigit():
                if dm.setdefault(c, y) != y:
                    ok = False
                    break
            elif c != y:
                ok = False
                break
        if ok:
            out.append(w)
    return out


fam = sys.argv[1]
ads = {"24J": [["Uege", "pl3e4e4e", "Al3n2ger", "Blep"], ["Epa2ge", "Ulge3r", "E4lpa2er"], ["Ra2", "Rln2de", "n2g", "Blep"], ["Erue3l3p", "S2e", "ubgr"]],
       "MA": [["Uhoe2", "gt3ge2", "oc2"], ["Tlc2e2"], ["gc2", "e2oa3e2e2g"], ["lngc2chc2"]],
       "2S": [["e4slno2sns2"], ["llzizirs", "Vezslel21", "i21214vl354"], ["Ll2epbl3p", "e213a2", "el2", "sn2", "cglps", "Begn"], ["dp", "egece3", "a2gee3s4e"], ["be3ps3"]]}[fam]
for an, AL in ALPHAS.items():
    n = len(AL)
    keys = [(f"shift{k}", [k]) for k in range(n)]
    keys += [(name, [AL.index(c) for c in name]) for name in ("CEAD", "ECAD", "CD", "DC")]
    for name, key in keys:
        for kind in ("vig", "beau"):
            for restart in ("word", "ad"):
                if len(key) == 1 and restart == "ad":
                    continue
                tot = 0
                found = []
                bad = False
                for ad in ads:
                    i = 0
                    for t in ad:
                        if restart == "word":
                            i = 0
                        s = []
                        for c in t:
                            if c.isdigit():
                                s.append(c)
                                continue
                            u = c.upper()
                            if u not in AL:
                                bad = True
                                s.append("#")
                                continue
                            x = AL.index(u)
                            k = key[i % len(key)]
                            s.append(AL[(x - k) % n] if kind == "vig" else AL[(k - x) % n])
                            i += 1
                        if len(t) >= 4:
                            h = match(s, t)
                            if h:
                                tot += len(t)
                                found.append(f"{t}={h[0]}")
                if tot >= 8:
                    print(an, name, kind, restart, tot, " ".join(found))
