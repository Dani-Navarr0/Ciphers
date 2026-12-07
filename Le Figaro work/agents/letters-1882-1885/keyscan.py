"""Apply a partial substitution key (cipher->plain) to every corpus ad; list ads with several
fully-decoded words that are dictionary words. python keyscan.py "o=R,g=E,..." [minwords]"""
import sys, re
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
from wsolve import load_dict

key = {kv.split("=")[0].lower(): kv.split("=")[1].upper() for kv in sys.argv[1].split(",")}
minw = int(sys.argv[2]) if len(sys.argv) > 2 else 2
D = load_dict("french", 60000)
for a in F.corpus():
    words = re.findall(r"[A-Za-z]+", F.strip_accents(a["ct"]))
    hits = []
    cover = 0
    tot = 0
    for w in words:
        lw = w.lower()
        tot += len(lw)
        if all(c in key for c in lw) and len(lw) >= 3:
            p = "".join(key[c] for c in lw)
            if p in D and not F.is_word(w):
                hits.append(f"{w}={p}")
        cover += sum(c in key for c in lw)
    if len(hits) >= minw:
        print(a["ref"], round(cover / max(1, tot), 2), hits, a["ct"][:90])
