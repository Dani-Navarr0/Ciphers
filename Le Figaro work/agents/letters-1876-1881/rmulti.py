"""Joint simple substitution (CCT annealer, several texts one key) on the three R ads, several languages."""
import sys
from lib import *

texts = ["Uml lvclm bfvn nvcf mdsxvsf vt Bevc rygf vlsy ckmagbxsn",
         "jaicr vbxus ilcui vljsc blsoi vlbio magvn",
         "cmbhs igevg sombac vgvoi nvusi cvac gsrmav"]
sel = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else [0, 1, 2]
langs = sys.argv[2:] or ["french", "english", "german", "italian", "spanish", "polish"]
tx = [texts[i] for i in sel]
for lang in langs:
    best = F.solve(tx, language=lang, homophonic=False, passes=6, steps=800_000, letters_only=True)
    print("==", lang)
    for fit, key, plains, alphabet in best[:2]:
        print(f"  {fit:.0f}", " | ".join(F.lay_over(tx, plains, letters_only=True)))
