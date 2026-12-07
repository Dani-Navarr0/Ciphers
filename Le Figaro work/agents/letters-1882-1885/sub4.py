"""Joint simple substitution on the four 1882-1883 'one writer' ads."""
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

texts = [
    "Hcmhjrs qccbstsjducm fshcbgraas shlct tqbs",
    "Ushbs Bdjx jddtshcr merjscqjdm gsoqshdrbt",
    "Smaadr sjdridqt mcnl roqsld bhstsbh Jshc gdts",
    "Rjlbqgs mhls qhshb schcgdbs",
]
lang = sys.argv[1] if len(sys.argv) > 1 else "french"
best = F.solve(texts, language=lang, homophonic=False, passes=6, steps=600_000, letters_only=True)
for fit, key, plains, alphabet in best[:4]:
    print(round(fit, 1), F.key_table(alphabet, key))
    for l in F.lay_over(texts, plains, letters_only=True):
        print("  ", l)
