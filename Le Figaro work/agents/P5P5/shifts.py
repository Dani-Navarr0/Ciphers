import sys
T = ["P5p5 1f6o3 v5pl4fa g8l1 eg81z3g3 p 85g g1nfi3co5o p7di2 3p3v g7u3 g1p3go 6i5p5a f8v2g53 fgo1l3ov 1l2 p1u1o53o",
     "P5p5 i3ov5 beo g1p3go gei7cao 1ge1 v5 p fez g8l1pu1 3v5ps51 cie 1 f2 pv2g53 1l2 p1u1o53o p3v g7u3 8s p3go",
     "P5P5 MGLEJ VEL2 MV3C6I2G8L1 I3ML3 L3SI2 GEP3P9F5 OSF8I15P G8S3CO5 S5SF3Z5O 6C8SP3GO 3VCLESI3I3 F3M1BP8"]
A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
CONS = "BCDFGHJKLMNPQRSTVWXZ"
mode = sys.argv[1] if len(sys.argv) > 1 else "full"
for k in range(26 if mode == "full" else 20):
    out = []
    for t in T:
        s = ""
        for ch in t.upper():
            if ch.isalpha():
                if mode == "full":
                    s += A[(A.index(ch) - k) % 26]
                else:
                    s += CONS[(CONS.index(ch) - k) % 20] if ch in CONS else ch.lower()
            elif ch.isdigit():
                s += "*"
            else:
                s += ch
        out.append(s)
    print(k, " | ".join(out))
