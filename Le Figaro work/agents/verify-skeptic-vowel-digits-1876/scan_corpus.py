"""Apply the Bonjour key to every corpus ad; list ads where >=3 digit-bearing tokens decode to French words/prefixes."""
import json, re
KEY = dict(zip("123456789", "AEIOUBCDF")); KEY.update({"a": "R", "b": "S", "c": "T", "d": "V", "e": "P"})
FR = set(w.strip().upper() for w in open(r"C:/Users/daniel.navarro/Documents/Cipher-Cracker-Toolkit-CCT-/Dictionaries/french.txt", encoding="utf-8"))
PR = set(w[:k] for w in FR for k in range(4, len(w)))
C = json.load(open(r"C:/Users/daniel.navarro/Documents/Figaro_work/corpus.json", encoding="utf-8"))
def rd(t): return "".join(KEY.get(c.lower() if c.isalpha() else c, c.upper()) for c in t)
for a in C:
    toks = [t for t in re.findall(r"[0-9A-Za-z]+", a["ct"]) if re.search(r"\d", t) and re.search(r"[A-Za-z]", t)]
    toks += [t for t in re.findall(r"[0-9A-Za-z]+", a["ct"]) if re.fullmatch(r"\d{2,}", t)]
    good = [(t, rd(t)) for t in toks if rd(t) in FR and len(rd(t)) >= 3 or rd(t) in PR]
    if len(good) >= 3:
        print(a["ref"], len(toks), good[:8])
