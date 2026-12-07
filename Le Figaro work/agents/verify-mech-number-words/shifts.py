"""Print every forward/backward shift on 26 and 25 letters that maps all numbers
of the ad into the alphabet, so the heading shift can be compared by eye."""
import json, re

CORPUS = r"C:\Users\daniel.navarro\Documents\Figaro_work\corpus.json"
ALPHAS = {"26": "ABCDEFGHIJKLMNOPQRSTUVWXYZ", "25": "ABCDEFGHIJKLMNOPQRSTUVXYZ"}
corpus = {a["ref"]: a for a in json.load(open(CORPUS, encoding="utf-8"))}

for ref in ("18980917", "18990223"):
    ct = corpus[ref]["ct"]
    head, body = ct.split(".", 1)
    words = [[int(x) for x in w.split()] for w in re.split(r"[:.]", body) if w.strip()]
    nums = [int(n) for w in words for n in w]
    print(ref, ct)
    for an, alpha in ALPHAS.items():
        L = len(alpha)
        for direction in ("fwd", "bwd"):
            for k in range(-30, 60):
                idx = [(n - k) if direction == "fwd" else (k - n) for n in nums]
                if min(idx) < 0 or max(idx) >= L:
                    continue
                txt = " ".join("".join(alpha[(n - k) if direction == "fwd" else (k - n)] for n in w)
                               for w in words)
                tag = " <== heading" if (direction == "fwd" and k == int(head)) else ""
                print(f"  {an} {direction} k={k:3d}: {txt}{tag}")
    print()
