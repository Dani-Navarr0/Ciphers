"""Independent verifier for the 'Simple keys' family (1882-1884).
Written from scratch; does not use the solver's code.
Alphabet: 25 letters without W, A=0 .. Z=24.
"""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")

ALPH = "ABCDEFGHIJKLMNOPQRSTUVXYZ"
IDX = {c: i for i, c in enumerate(ALPH)}

def dec_atbash(tok):
    out = []
    for ch in tok.upper():
        out.append(ALPH[24 - IDX[ch]] if ch in IDX else ch)
    return "".join(out)

def dec_caesar(tok, s):
    """cipher = plain + s (mod 25)  ->  plain = cipher - s"""
    out = []
    for ch in tok.upper():
        out.append(ALPH[(IDX[ch] - s) % 25] if ch in IDX else ch)
    return "".join(out)

def enc_caesar(tok, s):
    return "".join(ALPH[(IDX[ch] + s) % 25] if ch in IDX else ch for ch in tok.upper())

corpus = json.load(open(r"C:\Users\daniel.navarro\Documents\Figaro_work\corpus.json", encoding="utf-8"))
CT = {a["ref"]: a["ct"] for a in corpus}

# (ref, decoder, enciphered tokens as listed in key_spec, claimed raw decryption)
CASES = [
    ("18820406", dec_atbash, ["jqfqu", "lux", "j"],
     "Pensée. Rap. vs lett. 25 nov. chan. jam. PITIE NEC(?). P.!"),
    ("18820413", dec_atbash, ["qlef", "uxhqh"],
     "Etes s. pitié souff. aff. m. ne chang. pas, INUT. ECRIR."),
    ("18820418", dec_atbash, ["ke", "jz", "lq", "jnefk", "zdzl"],
     "21 OU 28 PA 5 NI 12 PLUTO AVAN 5 rue. A. X."),
    ("18840520-AZ15", lambda t: dec_caesar(t, -8), ["dvlj", "R", "Navff", "hgmj", "Egkrjl"],
     "A. Z. 15. 25. Ct LETR. A. VIENN POUR. MOSART. a. z. 15."),
    ("18840806-ArH", lambda t: dec_caesar(t, 1), ["gpvx", "bmmfs", "nfsdsf"],
     "Reç. jol. souv. reg, p. (P)OUV. ALLER v. remer. MERCRE. AH"),
    ("18830725", lambda t: dec_caesar(t, 4), ["Aszhvemx", "ehvixxi", "azkzi"],
     "Alberti: calme, prudence. VOUDRAIS ADRESSE ?VUGUE?."),
]

TOKRE = re.compile(r"[A-Za-zÀ-ÿ]+|\d+|[^\sA-Za-zÀ-ÿ\d]")

for ref, dec, toks, claim in CASES:
    ct = CT[ref]
    print("=" * 90)
    print(ref)
    print("  CT     :", ct)
    # replace each listed token (first whole-word occurrence, left to right)
    pieces = TOKRE.findall(ct)
    remaining = list(toks)
    out = []
    for p in pieces:
        if remaining and p == remaining[0]:
            out.append(dec(p)); remaining.pop(0)
        else:
            out.append(p)
    if remaining:
        print("  !! tokens not found in order:", remaining)
    mine = " ".join(out)
    print("  MINE   :", mine)
    print("  CLAIM  :", claim)
    cl = TOKRE.findall(claim)
    mi = TOKRE.findall(mine)
    print("  token-level diffs (mine vs claim):")
    import difflib
    sm = difflib.SequenceMatcher(a=mi, b=cl, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op != "equal":
            print("    ", op, mi[i1:i2], "->", cl[j1:j2])
    print("  every token decoded with this key (to check which are clear):")
    print("    ", [(p, dec(p)) for p in pieces if p.isalpha()])

print("=" * 90)
print("Extra checks")
print("18840806 gpvx->", dec_caesar("gpvx", 1), " qpvx->", dec_caesar("qpvx", 1))
print("18830725 azkzi all shifts 25:", [(s, dec_caesar("azkzi", s)) for s in range(25)])
print("VAGUE enc +4:", enc_caesar("VAGUE", 4))
print("MOZART enc -8:", enc_caesar("MOZART", -8), " MOSART:", enc_caesar("MOSART", -8))
print("18820406 lux atbash:", dec_atbash("lux"))
# 26-letter versions for azkzi
A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
print("azkzi all shifts 26:", [(s, "".join(A26[(A26.index(c) - s) % 26] for c in "AZKZI")) for s in range(26)])
import datetime
for d in (datetime.date(1882,4,21), datetime.date(1882,4,28), datetime.date(1882,5,5), datetime.date(1882,5,12)):
    print(d, d.strftime("%A"))
