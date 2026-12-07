import sys, re
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import figlib as F
ct = F.ads(["18911202-21"])[0]["ct"]
toks = re.findall(r"\d+|[a-z]", ct)
A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"; A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"
res = []
for al in (A26, A25):
    L = len(al)
    for s in (1, -1):
        for k in range(L):
            for tens in (0, 1):
                out = ""
                for t in toks:
                    if t.isalpha():
                        out += t.upper(); continue
                    n = int(t)
                    if tens and n >= 30:
                        out += "AEIOU"[min(n // 10 - 3, 4)]; continue
                    out += al[(s * n - k) % L]
                res.append((F.score(out), L, s, k, tens, out))
res.sort(reverse=True)
for r in res[:5]: print(r)
