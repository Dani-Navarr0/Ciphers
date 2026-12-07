import sys, collections
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import figlib as F
ct = F.ads(["18911202-21"])[0]["ct"]
print(ct)
import re
toks = re.findall(r"\d+|[a-z]", ct)
print(len(toks), toks)
c = collections.Counter(toks)
print(c.most_common())
mode = sys.argv[1] if len(sys.argv) > 1 else "s"
text = " ".join(toks[1:])  # drop heading 21? keep option
for drop in (0, 1):
    text = " ".join(toks[drop:])
    best = F.solve([text], language="french", homophonic=(mode == "h"), passes=8, steps=800000, digits="numbers")
    for fit, key, plains, alphabet in best[:3]:
        print(drop, round(fit, 1), plains[0])
        print("   ", F.key_table(alphabet, key).replace("\n", " | "))
