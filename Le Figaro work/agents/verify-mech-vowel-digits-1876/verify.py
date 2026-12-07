"""Independent mechanical check of the claimed VESPER / K. Y. keys (verifier's own code)."""
import json, sys, io, datetime

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
corpus = json.load(open(r"C:\Users\daniel.navarro\Documents\Figaro_work\corpus.json", encoding="utf-8"))
ads = {a["ref"]: a for a in corpus}

# Keys built from the key_spec text, not from the solver script.
kw = "LANDRECIES"
letters = []
for ch in kw:
    if ch not in letters:
        letters.append(ch)
vesper_key = {str(i + 1): letters[i] for i in range(len(letters))}
print("VESPER key from keyword:", vesper_key, "n =", len(letters))
ky_key = {"0": "D", "2": "I", "3": "O", "4": "A", "6": "E", "8": "M", "5": "U"}


def dec(tok, key):
    out = []
    for c in tok:
        if c.isdigit():
            out.append(key.get(c, "<" + c + "?>"))
        else:
            out.append(c.upper())
    return "".join(out)


for ref, key, enc_idx in [("18780201-VESPER", vesper_key, None), ("18780223-KY", ky_key, None)]:
    ct = ads[ref]["ct"]
    print("\n", ref, "| ct:", ct)
    print(" fields:", {k: v for k, v in ads[ref].items() if k != "ct"})
    toks = ct.split()
    for t in toks:
        print("   %-28s -> %s" % (t, dec(t.strip("."), key)))

# Specific checks
v = ads["18780201-VESPER"]["ct"].split()[-1].rstrip(".")
print("\nVESPER enciphered token:", v, "->", dec(v, vesper_key))
print("claimed: REVIENSDESUITECESTLAFIN match:", dec(v, vesper_key) == "REVIENSDESUITECESTLAFIN")
digits_used = sorted(set(c for c in v if c.isdigit()))
print("digits used in VESPER token:", digits_used)
ky_enc = "4835 s48602 p4l r3y g4l v2tr".split()
r = " ".join(dec(t, ky_key) for t in ky_enc)
print("KY ->", r, "| claim AMOU SAMEDI PAL ROY GAL VITR match:", r == "AMOU SAMEDI PAL ROY GAL VITR")
print("KY digits used:", sorted(set(c for t in ky_enc for c in t if c.isdigit())))
print("weekday 1878-02-23:", datetime.date(1878, 2, 23).strftime("%A"))
print("weekday 1878-02-01:", datetime.date(1878, 2, 1).strftime("%A"))
# Under VESPER key, what would the KY tokens give, and vice versa (consistency)
print("KY tokens via VESPER key:", " ".join(dec(t, vesper_key) for t in ky_enc))
print("VESPER token via KY key:", dec(v, ky_key))
print("'3' in VESPER heading under VESPER key:", vesper_key["3"])
