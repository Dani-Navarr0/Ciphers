import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\number-words")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import figlib as F
from shifts import ADS, words, dec
for ref in ADS:
    ws = words(ref)
    res = []
    for n25 in (0, 1):
        for back in (0, 1):
            for k in range(-30, 80):
                d = dec(ws, k, n25, back, 1)
                for rev in (0, 1, 2):
                    dd = [x[::-1] for x in d] if rev == 1 else (d if rev == 0 else [x[::-1] for x in d][::-1])
                    txt = "".join(dd)
                    sc = F.score(txt)
                    hits = sum(len(x) for x in dd if F.is_word(x) and len(x) > 1) / len(txt)
                    res.append((sc + 40 * hits, sc, hits, n25, back, k % (25 if n25 else 26), rev, " ".join(dd)))
    res.sort(reverse=True)
    print("=" * 20, ref)
    seen = set()
    for r in res[:8]:
        if r[-1] in seen:
            continue
        seen.add(r[-1])
        print(f"{r[0]:6.1f} sc={r[1]:5.1f} hits={r[2]:.2f} n25={r[3]} back={r[4]} k={r[5]} rev={r[6]} | {r[7]}")
