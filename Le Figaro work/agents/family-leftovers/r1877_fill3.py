"""18771108-R: t (attested only in AVEC) also free, plus e, r, y; B = U. French segmentation ranking."""
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\family-leftovers")
import seg
AL = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
res = []
for t in AL:
    for e in AL:
        for r in AL:
            for y in AL:
                full = "VOYAGEAVE" + t + "U" + e + "ES" + r + y + "TVENA" + y + "SPORTUGAL"
                c, w = seg.segment(full)
                res.append((c, t, e, r, y, " ".join(w)))
res.sort()
for x in res[:40]:
    print(f"{x[0]:.2f} t={x[1]} e={x[2]} r={x[3]} y={x[4]} {x[5]}")
