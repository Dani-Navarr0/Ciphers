"""18771108-R: wider fill: the capital B of 'Bevc' free (capital may be a misread), e, r, y free or null.
Ranks the middle passage 'AVEC' + B e v c r y g f v l s y + 'S PORTUGAL' by French segmentation."""
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\family-leftovers")
import seg

AL = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
OPT = list(AL) + [""]
res = []
lex = seg.lexicon()
for B in AL:
    for e in OPT:
        for r in OPT:
            for y in OPT:
                mid = B + e + "ES" + r + y + "TVENA" + y
                full = "AVEC" + mid + "SPORTUGAL"
                c, w = seg.segment(full)
                res.append((c, B, e or "-", r or "-", y or "-", w))
res.sort(key=lambda t: t[0])
seen = set()
n = 0
for c, B, e, r, y, w in res:
    s = " ".join(w)
    if s in seen:
        continue
    seen.add(s)
    print(f"{c:6.2f} B={B} e={e} r={r} y={y} {s}")
    n += 1
    if n >= 80:
        break
