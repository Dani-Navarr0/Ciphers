"""CCT annealer (letters only) on one text in several languages. python sublang.py "text" lang1 lang2 ..."""
import sys
from lib import *

txt = sys.argv[1]
for lang in sys.argv[2:]:
    best = F.solve([txt], language=lang, homophonic=False, passes=6, steps=800_000, letters_only=True)
    print("==", lang)
    for fit, key, plains, alphabet in best[:3]:
        print(f"  {fit:.0f}", F.lay_over([txt], plains, letters_only=True)[0])
