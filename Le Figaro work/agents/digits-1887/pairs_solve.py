"""Two-digit codes (pad odd tokens with 0 on the left 'L' or right 'R'), homophonic annealer."""
import sys
from common import *
side = sys.argv[1]
lang = sys.argv[2] if len(sys.argv) > 2 else "french"
data = ad_tokens()
syms = {}
texts = []
for ref, t in data:
    ws = []
    for w in t:
        w = w.replace("?", "")
        if len(w) % 2:
            w = "0" + w if side == "L" else w + "0"
        p = [w[i:i + 2] for i in range(0, len(w), 2)]
        ws.append(p)
        for s in p:
            syms.setdefault(s, len(syms))
    texts.append(ws)
# CCT tokenizer: use letters a-z + A-Z + digits as distinct symbols (case sensitive)
CH = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
lab = {s: CH[i] for s, i in syms.items()}
print(len(syms))
lt = [" ".join("".join(lab[s] for s in w) for w in ws) for ws in texts]
best = F.solve(lt, language=lang, homophonic=True, passes=3, steps=800000, case_sensitive=True, digits="never" if False else "auto")
for fit, key, plains, alph in best[:2]:
    print(fit)
    for ws, pl in zip(texts, plains):
        out, k = [], 0
        for w in ws:
            out.append(pl[k:k + len(w)].lower()); k += len(w)
        print("  ", " ".join(out))
