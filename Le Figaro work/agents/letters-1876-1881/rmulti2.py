"""Joint substitution on R ads, more passes, print keys."""
import sys
from lib import *

texts = ["Uml lvclm bfvn nvcf mdsxvsf vt Bevc rygf vlsy ckmagbxsn",
         "jaicr vbxus ilcui vljsc blsoi vlbio magvn",
         "cmbhs igevg sombac vgvoi nvusi cvac gsrmav"]
sel = [int(x) for x in sys.argv[1].split(",")]
lang = sys.argv[2]
passes = int(sys.argv[3])
tx = [texts[i] for i in sel]
best = F.solve(tx, language=lang, homophonic=False, passes=passes, steps=1_500_000, letters_only=True, seed=11)
seen = set()
for fit, key, plains, alphabet in best:
    s = " | ".join(plains)
    if s in seen:
        continue
    seen.add(s)
    print(f"{fit:.0f}", s)
    print("    ", F.key_table(alphabet, key).replace("\n", " || "))
