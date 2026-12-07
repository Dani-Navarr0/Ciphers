"""Skeptic checks for the two late L. C. 15 ads (18791021, 18801010) under the fixed family key.
1. mechanical decode (own implementation)
2. French 5-gram score of the decode vs. 20000 random shuffles of the same ciphertext symbols (same key)
3. family-vocabulary coverage (tokens of the 14 solved ads, built here from their raw decryptions) vs. shuffles
4. control: the family key applied to every other digit+lower-case ad of the corpus: symbol compatibility and score
"""
import sys, re, random, json
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

KEY = {"3": "A", "s": "B", "h": "C", "p": "D", "m": "E", "4": "F", "b": "G", "r": "H", "7": "I", "u": "J",
       "2": "L", "y": "M", "g": "N", "t": "O", "8": "P", "a": "Q", "6": "R", "0": "S", "o": "S", "9": "T",
       "d": "U", "5": "V", "q": "X", "n": "Z", "i": "OU", "1": "EU"}

def body(ct):
    ct = re.sub(r"^\s*L\.?\s*[CG]\.?\s*15\.\s*(—\s*)?", "", ct)
    return re.sub(r"[^A-Za-z0-9]", "", ct)

corp = {a["ref"]: a for a in F.corpus()}
TARGET = ["18791021-LC15", "18801010-LC15"]
CLAIM = {"18791021-LC15": "MERCCHERADORQUBONHREVFMREVENMILB",
         "18801010-LC15": "REVPARVBBMALHSVOUSMBBTENDTADTOUJ"}

def dec(s):
    return "".join(KEY.get(c.lower(), "?") for c in s)

print("== 1. mechanical decode")
for r in TARGET:
    b = body(corp[r]["ct"])
    d = dec(b)
    print(r, b, len(b), "->", d, "match claim:", d == CLAIM[r])

# family vocabulary from the 14 solved raw decryptions (read from the repo files)
import glob, os
fam = r"C:\Users\daniel.navarro\Documents\Ciphers\Solved\Le Figaro\to be reported\1879-1881 L. C. 15 family"
raws = []
for f in glob.glob(os.path.join(fam, "*.md")):
    if f.endswith("README.md"):
        continue
    t = open(f, encoding="utf-8").read()
    m = re.search(r"\*\*Raw decryption\*\*\s*\n\s*\n> (.*)", t)
    raws.append(re.sub(r"^L\. C\. 15\.\s*(—\s*)?", "", m.group(1)).replace(".", "").replace(" ", ""))
print("solved raws", len(raws))

print("\n== 2. 5-gram score of decode vs shuffles (same key)")
N = 20000
for r in TARGET:
    b = body(corp[r]["ct"]).lower()
    real = F.score(dec(b))
    rnd = random.Random(1)
    lst = list(b)
    sc = []
    for _ in range(N):
        rnd.shuffle(lst)
        sc.append(F.score(dec("".join(lst))))
    ge = sum(1 for x in sc if x >= real)
    sc.sort()
    print(r, "real %.1f" % real, "shuffle median %.1f  p99 %.1f  max %.1f" % (sc[N // 2], sc[int(N * .99)], sc[-1]),
          "n>=real:", ge, "/", N)
# solved ads for calibration
rs = [F.score(x) for x in raws]
print("solved 14 ads score: min %.1f median %.1f max %.1f" % (min(rs), sorted(rs)[7], max(rs)))
