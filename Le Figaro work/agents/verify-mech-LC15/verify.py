# Independent verifier for the L. C. 15 family claim (written from scratch, not the solver's script).
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
CORPUS = r"C:\Users\daniel.navarro\Documents\Figaro_work\corpus.json"

# key_spec, cipher -> plain, transcribed literally from the claim
SPEC = "0=S, o=S, 1=EU, 2=L, 3=A, 4=F, 5=V, 6=R, 7=I, 8=P, 9=T, a=Q, b=G, d=U, g=N, h=C, i=OU, m=E, n=Z, p=D, q=X, r=H, s=B, t=O, u=J, y=M"
KEY = {}
for part in SPEC.split(","):
    c, p = part.strip().split("=")
    KEY[c] = p
KEY_L = dict(KEY); KEY_L["l"] = "EU"   # spec: l transcribed for the 1 glyph in 18801019

CLAIMS = {
"18790809-LC15": "L. C. 15. — TRISTESANSVOUSNOUJOURSPLUSAIMEEMILBAIS.",
"18790917-LC15": "L. C. 15. — LULETTREMERCIVAISTRESBIENTADORE.",
"18790924-LC15": "L. C. 15. BENISLETTESCONSOLENTVAISBIENTADORE.",
"18791007-LC15": "L. C. 15. RECULETTRESEXQUISESNAIPUECRIREVAISBIENREVENUPARISTADOREBAIJEUNESTRISTEM.",
"18791015-LC15": "L. C. 15. — ONCLEMORTSUISSEULECRIVEZVAISBIENMB.",
"18791021-LC15": "L. C. 15. — MERCCHERADORQUBONHREVFMREVENMILB.",
"18800828-LC15": "L. C. 15. TRISTEVOUSADTOUJVBDESNOUVMTENBAI.",
"18800905-LC15": "L. C. 15. RECLETRSTE BENTADVBMBREVBIE NTPAR.",
"18800912-LC15": "L. C. 15. ECRIVPARPRAV VENDTADVBMBRE CLET.",
"18800919-LC15": "L. C. 15. — PARTLUNDCRAIGNPASECRTADVBMB.",
"18800926-LC15": "L. C. 15. — RECLETNULCHASSPENSQTOITADFOLVBMB.",
"18801003-LC15": "L. C. 15. MERCLETAMIADORRENTRLUNDPARVBMB.",
"18801010-LC15": "L. C. 15. — REVPARVBBMALHSVOUSMBBTENDTADTOUJ.",
"18801019-LC15": "L. C. 15. ENCDEUTLONGSEMTADFOURECLETTVBMB.",
"18801026-LC15": "L. C. 15. AMADORTATTIMPATQUJOIRECLETVBMB.",
"18810424-LC15": "L. C. 15. TOUJSOUFFCEPMIOUESTPLUNDDESOLTADMB.",
}

HEAD = re.compile(r"^\s*L\.?\s*[CG]\.?\s*15\.\s*")

def body_of(s):
    m = HEAD.match(s)
    rest = s[m.end():]
    rest = rest.lstrip("\u2014\ufffd- ")  # dash in clear
    return rest

def dec(body, key):
    toks = []
    for ch in body:
        c = ch.lower()
        if c in key:
            toks.append((ch, key[c]))
        elif ch.isalnum():
            toks.append((ch, "<?%s?>" % ch))
        else:
            toks.append((ch, None))  # punctuation/space kept
    return toks

corpus = {a["ref"]: a for a in json.load(open(CORPUS, encoding="utf-8"))}
used_c = set(); used_p = {}
for ref, claim in CLAIMS.items():
    ct = corpus[ref]["ct"]
    body = body_of(ct)
    toks = dec(body, KEY_L)
    mine = "".join(p if p is not None else ch for ch, p in toks)
    cl_body = body_of(claim)
    same = (mine == cl_body)
    print("=" * 100)
    print(ref, "MATCH" if same else "DIFF")
    print("  CT   :", ct)
    print("  body :", body)
    print("  mine :", mine)
    print("  claim:", cl_body)
    # also strict variant without l
    strict = "".join(p if p is not None else ch for ch, p in dec(body, KEY))
    if strict != mine:
        print("  strict(no l):", strict)
    # alignment per symbol
    print("  align:", " ".join("%s=%s" % (ch, p) for ch, p in toks if p is not None))
    for ch, p in toks:
        if p is not None:
            used_c.add(ch.lower()); used_p.setdefault(p, set()).add(ch.lower())
    if not same:
        # find first difference
        for i, (a, b) in enumerate(zip(mine, cl_body)):
            if a != b:
                print("  first diff at", i, repr(mine[i:i+10]), "vs", repr(cl_body[i:i+10])); break
        else:
            print("  length differs", len(mine), len(cl_body))
    # heading check
    print("  head CT:", repr(HEAD.match(ct).group(0)), "| claim head:", repr(HEAD.match(claim).group(0)))

print("=" * 100)
print("cipher symbols used:", "".join(sorted(used_c)))
print("unused key symbols:", sorted(set(KEY_L) - used_c))
for p in sorted(used_p):
    print(p, sorted(used_p[p]))
