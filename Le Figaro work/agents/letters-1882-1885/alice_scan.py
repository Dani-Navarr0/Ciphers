"""Find corpus ads whose letters stay inside the Alice key-phrase letter set."""
import re, sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
S = set("abcegilmnost")
for a in F.corpus():
    words = re.findall(r"[a-zA-Zéèêàùç]+", F.strip_accents(a["ct"]).lower())
    letters = "".join(words)
    if len(letters) < 12:
        continue
    inset = sum(c in S for c in letters) / len(letters)
    # fraction of words not French/English
    if inset > 0.93:
        print(round(inset, 2), a["ref"], a["ct"][:110])
