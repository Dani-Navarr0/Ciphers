"""Independent verifier for the claimed 'Alice' family (Le Figaro 2 and 7 April 1882).

Written from the key_spec only (no reuse of the solver's script).
Key phrase under plain A..Z (positions 1..26): A L I C E E S T B I E N M O N G E N T I L ? ? ? O ?
Encryption: plain letter k -> phrase letter P[k], with superscript n = count of P[k] in P[1..k] (n>1 printed).
Decryption: cipher letter c with superscript n -> the plain letter of the n-th occurrence of c in the phrase.
"""
import json
import itertools
import sys

sys.stdout.reconfigure(encoding="utf-8")

ALPH = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
PHRASE = "ALICEESTBIENMONGENTIL???O?"   # 26 positions, '?' = unattested
assert len(PHRASE) == 26

# decryption table: (cipher letter, occurrence) -> plain
DEC = {}
for k, p in enumerate(PHRASE):
    if p == "?":
        continue
    n = PHRASE[:k + 1].count(p)
    DEC[(p.lower(), n)] = ALPH[k]


def options(c):
    """all plain letters a cipher letter can stand for (any superscript)."""
    return [DEC[(c, n)] for n in range(1, 6) if (c, n) in DEC]


def dec_marked(letters):
    """letters: list of (cipher_letter, superscript) pairs."""
    out = []
    for c, n in letters:
        out.append(DEC.get((c.lower(), n), "<" + c + str(n) + ">"))
    return "".join(out)


print("Decryption table:")
for c in sorted({c for c, _ in DEC}):
    print("  ", c, "->", ", ".join(f"{c}{n if n > 1 else ''}={DEC[(c, n)]}" for n in range(1, 6) if (c, n) in DEC))

corpus = json.load(open(r"C:\Users\daniel.navarro\Documents\Figaro_work\corpus.json", encoding="utf-8"))
ct = {a["ref"]: a["ct"] for a in corpus}

# ---------------- 18820407-G: superscripts printed ----------------
print("\n18820407-G corpus ct:", ct["18820407-G"])
# Superscript placement as I read it on the scan (verified by pixel crops, see crop_check.py):
words_0407 = [
    ("Gat",    [1, 1, 2]),
    ("mnoev",  [1, 2, 2, 1, 1]),
    ("einbne", [1, 1, 3, 1, 3, 1]),
    ("inlie",  [1, 2, 2, 3, 1]),
    ("tlbi",   [1, 2, 1, 3]),
    ("cnaoit", [2, 3, 1, 1, 1, 2]),
    ("nbsoe",  [1, 1, 1, 1, 1]),
    ("Anbie",  [1, 1, 1, 1, 1]),
]
# check the words agree with the corpus transcription
ctw = ct["18820407-G"].split("\\n")[1].replace(".", "").split()
assert [w for w, _ in words_0407] == ctw, (ctw, [w for w, _ in words_0407])
nmarks = sum(1 for _, s in words_0407 for x in s if x > 1)
print("number of superscripts used:", nmarks, " (printed row: '2 22 3 3 223 23 23 2' = 13 digits)")
claimed_0407 = "PAS MOYE(N) ECRIRE COUTE HUIT (F)RANCS LIGNE. ALICE."
out = []
for w, sup in words_0407:
    out.append(dec_marked(list(zip(w, sup))))
print("my decode   :", " ".join(out))
print("claimed raw :", claimed_0407)
# with the two claimed printer errors applied: c2 -> e2, final v -> o
fix = dict(words_0407)
fixed = []
for w, sup in words_0407:
    ww = w
    if w == "cnaoit":
        ww = "enaoit"
    if w == "mnoev":
        ww = "mnoeo"
    fixed.append(dec_marked(list(zip(ww, sup))))
print("with c2->e2, v->o:", " ".join(fixed))

# alternative phrase ALICECST... (F = c2): E occurrences shift
ALT = "ALICECSTBIENMONGENTIL???O?"
DEC_ALT = {}
for k, p in enumerate(ALT):
    if p == "?":
        continue
    n = ALT[:k + 1].count(p)
    DEC_ALT[(p.lower(), n)] = ALPH[k]
alt = []
for w, sup in words_0407:
    alt.append("".join(DEC_ALT.get((c.lower(), n), "<" + c + str(n) + ">") for c, n in zip(w, sup)))
print("ALICECST alt:", " ".join(alt))

# re-encryption check of the claimed plaintext words
def enc(word, phrase=PHRASE):
    res = []
    for ch in word:
        k = ALPH.index(ch)
        p = phrase[k]
        if p == "?":
            res.append("?")
            continue
        n = phrase[:k + 1].count(p)
        res.append(p.lower() + (str(n) if n > 1 else ""))
    return " ".join(res)

for w in ["PAS", "MOYEN", "ECRIRE", "COUTE", "HUIT", "FRANCS", "LIGNE", "ALICE"]:
    print("   enc", w, "=", enc(w))

# ---------------- 18820402: no superscripts ----------------
print("\n18820402 corpus ct:", ct["18820402"])
tok = ct["18820402"].replace(".", "").split()
claimed_0402 = "HENRI J(E) TAIMERAI TOUJOURS ET JE SERAI FIDÈLE JE PLEURE JE NAI PAS LE SOU MADAME ?…? EN DEMANDE RÉPONDS MOI DE SUITE ALICE".split()
assert len(tok) == len(claimed_0402), (len(tok), len(claimed_0402))
for w, r in zip(tok, claimed_0402):
    rr = r.replace("(", "").replace(")", "")
    opts = []
    for c in w:
        if c.lower() in "éè":
            opts.append(c.upper())
        else:
            opts.append("".join(options(c.lower())) or "?")
    if r == "?…?":
        status = "unread"
    elif len(rr) != len(w):
        status = "LENGTH MISMATCH"
    else:
        bad = [i for i, (x, o) in enumerate(zip(rr, opts)) if x not in o]
        status = "ok" if not bad else "NOT IN OPTIONS at pos " + ",".join(str(i + 1) for i in bad)
    print(f"  {w:9s} {'/'.join(opts):40s} {r:9s} {status}")

# enumerate the unread name
print("\n'lnaci' all readings:", ["".join(t) for t in itertools.product(*[options(c) for c in "lnaci"])])
# if c were a misprint for e (as in 'ic')
print("'lnaei' all readings:", ["".join(t) for t in itertools.product(*[options(c) for c in "lnaei"])])

# re-encryption of the 0402 reading -> what the writer should have written (without superscripts)
print("\nre-encryption of 0402 reading (letters only):")
for w, r in zip(tok, claimed_0402):
    rr = r.replace("(", "").replace(")", "")
    if r == "?…?":
        continue
    e = "".join(("?" if ch not in ALPH else PHRASE[ALPH.index(ch)].lower()) if ch not in "ÉÈ" else ch.lower() for ch in rr)
    flag = "" if e == w.lower() else "   <-- differs from print"
    print(f"  {r:9s} -> {e:9s} printed {w}{flag}")
