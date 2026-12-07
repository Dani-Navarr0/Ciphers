import sys, re
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import figlib as F
ct = F.ads(["18911202-21"])[0]["ct"]
toks = re.findall(r"\d+|[a-z]", ct)
split = sys.argv[2] == "split"
if split:
    toks = [c for t in toks for c in t]
text = " ".join(toks)
for lang in sys.argv[1].split(","):
    best = F.solve([text], language=lang, homophonic=False, passes=6, steps=600000, digits="numbers")
    for fit, key, plains, alphabet in best[:2]:
        print(lang, round(fit, 1), plains[0])
