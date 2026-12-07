"""Simple substitution (CCT annealer) on each ad's enciphered part, French and English."""
import sys
from lib import *
from enc import ENC

refs = sys.argv[1:] or list(ENC)
for ref in refs:
    txt = ENC[ref]
    for lang in ("french", "english"):
        best = F.solve([txt], language=lang, homophonic=False, passes=6, steps=600_000, letters_only=True)
        print("==", ref, lang)
        for fit, key, plains, alphabet in best[:3]:
            lay = F.lay_over([txt], plains, letters_only=True)[0]
            print(f"  {fit:.0f}", plains[0])
            print("     ", F.key_table(alphabet, key).replace("\n", " | "))
