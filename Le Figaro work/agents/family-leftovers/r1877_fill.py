"""18771108-R: fill the unknown cipher letters e, r, y (R letters key) exhaustively and rank by
French word segmentation + 5-gram score of the whole ad text."""
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\family-leftovers")
import figlib as F
import seg

KEY = dict(a="R", b="U", c="S", d="Y", f="V", g="T", h="H", i="I", k="P", l="N", m="O", n="L",
           o="M", s="A", t="C", u="B", v="E", x="G")
ct = "Uml lvclm bfvn nvcf mdsxvsf vt Bevc rygf vlsy ckmagbxsn"
letters = "".join(c for c in ct.lower() if c.isalpha())
AL = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
res = []
for e in AL:
    for r in AL:
        for y in AL:
            k = dict(KEY, e=e, r=r, y=y)
            pt = "".join(k[c] for c in letters)
            mid = pt[len("BONNESNOUVELLESVOYAGEAVEC"):]
            c, w = seg.segment(mid)
            res.append((c, e, r, y, pt, w))
res.sort(key=lambda t: t[0])
for c, e, r, y, pt, w in res[:60]:
    print(f"{c:6.2f} e={e} r={r} y={y} {' '.join(w)}  ng={F.score(pt):.1f}")
