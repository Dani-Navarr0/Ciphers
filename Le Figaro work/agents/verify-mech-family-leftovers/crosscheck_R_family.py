"""Cross-check: how many of the 1877 key's 15 mappings are confirmed by the sibling ads 18790814-R and 18801105-R
(as read in their claimed raw decryptions). Own code; claims typed from the family .md files."""
K77 = dict(a="R", b="U", c="S", d="Y", f="V", g="T", k="P", l="N", m="O", n="L", s="A", t="C", u="B", v="E", x="G")
sib = {
    "18790814-R": ("jaicr vbxus ilcui vljsc blsoi vlbio magvn", "PRISD EUXBA INSBI ENPAS UNAMI ENUIM ORTEL"),
    "18801105-R": ("cmbhs igevg sombac vgvoi nvusi cvac gsrmav", "SOUHA IT?ET AMOURS ETEMI LEBAI SERS TADORE"),
}
seen = {}
for ref, (ct, pt) in sib.items():
    ct = ct.replace(" ", ""); pt = pt.replace(" ", "")
    assert len(ct) == len(pt), ref
    for c, p in zip(ct, pt):
        if p == "?":
            continue
        seen.setdefault(c, set()).add((p, ref))
agree, clash, absent = [], [], []
for c, p in sorted(K77.items()):
    if c not in seen:
        absent.append(c)
        continue
    ps = {x[0] for x in seen[c]}
    (agree if ps == {p} else clash).append((c, p, sorted(ps)))
print("1877 mappings agreeing with sibling ads:", len(agree), agree)
print("clashes:", clash)
print("1877 mappings not attested in siblings:", absent)
print("sibling-only cipher letters:", {c: sorted(v) for c, v in seen.items() if c not in K77})
