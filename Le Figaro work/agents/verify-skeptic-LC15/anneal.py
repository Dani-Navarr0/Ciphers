"""Blind annealer test: (a) all 16 ads jointly, (b) shuffled symbols (same counts), (c) the claimed key's score."""
import json, random, sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

HERE = r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\verify-skeptic-LC15"
bodies = json.load(open(HERE + r"\bodies.json"))
texts = [b.lower().replace("l", "1") for b in bodies.values()]
KEY = {"0": "S", "1": "E", "2": "L", "3": "A", "4": "F", "5": "V", "6": "R", "7": "I", "8": "P", "9": "T",
       "a": "Q", "b": "G", "d": "U", "g": "N", "h": "C", "i": "O", "m": "E", "n": "Z", "o": "S", "p": "D",
       "q": "X", "r": "H", "s": "B", "t": "O", "u": "J", "y": "M"}


def claimed(t):
    return "".join(KEY[c] for c in t if c in KEY)


cl = [claimed(t) for t in texts]
print("claimed-key score (OU->O, EU->E):", round(F.score("".join(cl)), 2))
best = F.solve(texts, language="french", passes=4, steps=1_000_000, case_sensitive=False)
for fit, key, plains, alpha in best[:2]:
    print("fit", fit)
    print(F.key_table(alpha, key))
    agree = 0
    for p, c in zip(plains, cl):
        print(" ", p)
    joined = "".join(plains)
    print("score", round(F.score(joined), 2), "letters agreeing with claim",
          sum(a == b for a, b in zip(joined, "".join(cl))), "/", len(joined))

# shuffled control: same symbols, random order, same ad lengths
rnd = random.Random(1)
allsym = [c for t in texts for c in t if c.isalnum()]
for trial in range(2):
    rnd.shuffle(allsym)
    sh, k = [], 0
    for t in texts:
        n = sum(c.isalnum() for c in t)
        sh.append("".join(allsym[k:k + n])); k += n
    b = F.solve(sh, language="french", passes=2, steps=1_000_000, case_sensitive=False)
    print("SHUFFLED", trial, "fit", b[0][0], "score", round(F.score("".join(b[0][2])), 2))
    for p in b[0][2][:5]:
        print(" ", p)
