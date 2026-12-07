import sys, re
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\LC15-late")
import figlib as F
import tele as T

OLDKEY = {"3": "A", "s": "B", "h": "C", "p": "D", "m": "E", "4": "F", "b": "G", "r": "H", "7": "I", "u": "J", "2": "L",
          "y": "M", "g": "N", "t": "O", "8": "P", "a": "Q", "6": "R", "0": "S", "o": "S", "9": "T", "d": "U", "5": "V",
          "q": "X", "n": "Z", "i": "OU", "1": "EU", "l": "EU"}
lex = T.build_lex(True)
texts = []
for a in F.ads(T.OLD_REFS):
    body = re.sub(r"^.*?15\.\s*(—\s*)?", "", a["ct"])
    texts.append(re.sub(r"[^A-Za-z0-9]", "", body).lower())
tot = 0
for t in texts:
    p = "".join(OLDKEY[c] for c in t)
    sc, seg = T.segment(p, lex)
    tot += sc
    print(round(sc, 1), seg)
syms = sorted(set("".join(texts)))
keyl = [OLDKEY[c] for c in syms]
pri = sum(T.PRIOR[k] for k in keyl) - T.HOMO * (len(keyl) - len(set(keyl)))
print("total", round(tot, 1), "prior", pri, "=", round(tot + pri, 1))
