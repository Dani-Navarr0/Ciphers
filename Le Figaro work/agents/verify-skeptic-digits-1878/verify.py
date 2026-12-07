"""Skeptic checks of the claimed M. D. G. digit key (independent of the solver's scripts)."""
import random
import re
import sys
import time
from collections import Counter

sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

KEY = {"1": "R", "2": "O", "3": "S", "4": "I", "5": "T", "6": "A", "7": "U", "8": "L", "9": "N",
       "10": "E", "30": "D", "40": "M", "50": "V", "60": "C", "70": "F", "80": "H", "90": "P"}

# taken from corpus.txt (transcriptions), only the digit groups; 18790510 with the scan reading 103 103
ADS = {
    "18780608-GPM": "105 70643404404",
    "18780707-GDMP": "9086930782750110",
    "18780928-MDG": "57 108810 30 1060109054 29-406 123 10 64 40 10 10",
    "18781109-MDG": "40101604 901054510 12310 6080101410 96 50 110 30 10 510 3650241 40863010 91039010 110 90873 510 50 241 4604",
    "18790510-GDM": "96 50 110 10 40561 57 10 3 71 36 9 10 6 3 40 4 19 10 5 106 0 14 3 90235 10 11035 695 10 64 40 10 4024 105 9 10 30 103 103 90 10 110",
}


def suffix_tokens(ct):
    return re.findall(r"[1-9]0*", re.sub(r"\D", "", ct))


def prefix_tokens(ct):
    return re.findall(r"0*[1-9]", re.sub(r"\D", "", ct))


def digit_tokens(ct):
    return list(re.sub(r"\D", "", ct))


def run(label, token_lists, passes=4, steps=600_000, show=True):
    texts = [" ".join(t) for t in token_lists]
    t0 = time.time()
    best = F.solve(texts, language="french", homophonic=False, passes=passes, steps=steps, digits="numbers")
    dt = time.time() - t0
    fit, key, plains, alphabet = best[0]
    joined = "".join(plains)
    print(f"== {label}: best fit {fit:.1f}, all fits {[round(b[0],1) for b in best]}, "
          f"score/letter {F.score(joined):.1f}, {dt:.1f}s")
    if show:
        print("   key:", F.key_table(alphabet, key))
        for p in plains:
            print("   ", p)
    return best


def claimed_plain(toks):
    return "".join(KEY.get(t, "?") for t in toks)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "mech"
    toks = {r: suffix_tokens(c) for r, c in ADS.items()}
    if mode == "mech":
        allt = []
        for r, t in toks.items():
            p = claimed_plain(t)
            allt += t
            print(r, len(t), p, f"score {F.score(p):.1f}" if len(p) >= 5 else "")
        c = Counter(allt)
        print("total symbols", len(allt), "distinct", len(c))
        print(sorted(c.items(), key=lambda kv: -kv[1]))
        # alternative tokenizations: which tokens arise?
        for r, ct in ADS.items():
            print(r, "prefix:", prefix_tokens(ct))
    elif mode == "joint":
        long3 = ["18780928-MDG", "18781109-MDG", "18790510-GDM"]
        run("joint 3 long ads, suffix-0", [toks[r] for r in long3])
        run("joint all 5 ads, suffix-0", [toks[r] for r in ADS])
    elif mode == "single":
        for r in ["18781109-MDG", "18790510-GDM", "18780928-MDG"]:
            run(f"single {r}", [toks[r]])
    elif mode == "shuffle":
        long3 = ["18780928-MDG", "18781109-MDG", "18790510-GDM"]
        for seed in range(3):
            rng = random.Random(100 + seed)
            sh = []
            for r in long3:
                t = toks[r][:]
                rng.shuffle(t)
                sh.append(t)
            run(f"shuffled tokens seed {seed}", sh)
    elif mode == "rival":
        long3 = ["18780928-MDG", "18781109-MDG", "18790510-GDM"]
        run("prefix-0 tokens (0*[1-9])", [prefix_tokens(ADS[r]) for r in long3])
        run("one digit = one symbol", [digit_tokens(ADS[r]) for r in long3])
        run("printed groups as symbols", [ADS[r].replace("-", " ").replace(".", " ").split() for r in long3])
