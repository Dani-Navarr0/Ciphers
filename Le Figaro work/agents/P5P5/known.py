import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
T = ["P5p5 1f6o3 v5pl4fa g8l1 eg81z3g3 p 85g g1nfi3co5o p7di2 3p3v g7u3 g1p3go 6i5p5a f8v2g53 fgo1l3ov 1l2 p1u1o53o",
     "P5p5 i3ov5 beo g1p3go gei7cao 1ge1 v5 p fez g8l1pu1 3v5ps51 cie 1 f2 pv2g53 1l2 p1u1o53o p3v g7u3 8s p3go",
     "P5P5 MGLEJ VEL2 MV3C6I2G8L1 I3ML3 L3SI2 GEP3P9F5 OSF8I15P G8S3CO5 S5SF3Z5O 6C8SP3GO 3VCLESI3I3 F3M1BP8"]
A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
keys = {
    "onewriter": "7 1 3 4 6 2 a m 5 n d 0 8 c r b s e t f p j h l g k",
    "47-2F": "4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q",
    "LC15": "3 s h p m 4 b r 7 u . 2 y g t 8 a 6 0/o 9 d 5 . q . n",
    "louis": "o 9 8 7 6 5 4 3 2 1 0 m l k j i h g f e d c b . . q",
    "berthe": "l k n f h j o p q e . x u g i v y c d b s r . . t z",
}
def inv(spec):
    m = {}
    for p, c in zip(A, spec.split()):
        for s in c.split("/"):
            if s != ".":
                m[s] = p
    return m
extra = {
    "bonjour": dict(zip("123456789abcde", "AEIOUBCDFRSTVP")),
    "B": dict(zip("1234567890", "LMNRSAEIOU")),
    "LRG": dict(zip("0123456789", "LTISANEROU")),
    "R1879-single": dict(zip("12356789", "CDABOIFE")),
    "222": None, "lili": None,
}
def dec(m, t, default_shift=None):
    out = ""
    for ch in t.lower():
        if ch in m:
            out += m[ch]
        elif ch.isalnum():
            out += ch.lower() if default_shift is None else default_shift(ch)
        else:
            out += ch
    return out
for name, spec in keys.items():
    m = inv(spec)
    print(name)
    for t in T:
        print("   ", dec(m, t))
for name, m in extra.items():
    if m is None:
        continue
    print(name)
    for t in T:
        print("   ", dec(m, t))
# 222: vowels 1-5, others previous letter (cipher = plain-1 -> plain = cipher+1)
v = dict(zip("12345", "AEIOU"))
for name, sh in (("222", 1), ("lili", -1)):
    m = dict(v)
    if name == "lili":
        m["0"] = "N"
    print(name)
    for t in T:
        print("   ", dec(m, t, lambda c: A[(A.index(c.upper()) + sh) % 26] if c.isalpha() else c))
