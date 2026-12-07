"""5-gram French score (figlib.score, CCT model) of the claimed reading and the alternatives found by
verify0229.py (each alternative needs one freed symbol occurrence, like the claim)."""
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

cands = [
    ("claimed (s=M)", "CHER ANGE TOUT MON BONHEUR MA VIE A BIENTOT"),
    ("claimed alt (s=S)", "CHER ANGE TOUT SON BONHEUR SA VIE A BIENTOT"),
    ("v free in BONHEUR", "HIER ANGE TOUT SON BONHEUR SA CLE A BIENTOT"),
    ("v free in BONHEUR", "FIER ANGE TOUT MON BONHEUR MA CLE A BIENTOT"),
    ("8 free in zv10989", "PRET JUGE SONS DOU COURENT DJ VIE J CREUSOT"),
    ("8 free in zv10989", "PLAT JURA SONS DOU COULANT DJ VIA J CLAUSES"),
    ("0 free in zv10989", "FAUT PROU SELS MER HERAULT MP DCU P HAUSSES"),
    ("0 free in z80v1dh", "BRAD LIGA SENS CEI FERRAND CL QUA L FRAISES"),
    ("8 free in z80v1dh", "PLAT KUMA SENS JEU COULANT JK VIA K CLAUSES"),
    ("strict key, no exception", "CHER ANGE TOUT MON BONHEUR MA VIE A BHENTOT"),
]
for label, t in cands:
    print(f"{F.score(t.replace(' ', '')):6.1f}  {label:26s} {t}")
