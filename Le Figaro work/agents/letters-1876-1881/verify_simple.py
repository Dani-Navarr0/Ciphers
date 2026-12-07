A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"   # 25 letters, no W


def caesar25(t, k):  # plain = cipher - k on A25
    return "".join(A25[(A25.index(c) - k) % 25] if c in A25 else c for c in t.upper())


def atbash25(t):     # plain index = 24 - cipher index on A25
    return "".join(A25[24 - A25.index(c)] if c in A25 else c for c in t.upper())


PAIRS = dict(zip("MAGEROLIPUTY", "AMEGORILUPYT"))  # M<->A G<->E R<->O L<->I P<->U T<->Y


def mageroliputy(t):
    return "".join(PAIRS.get(c, c) for c in t.upper())


R = dict(a="R", b="U", c="S", d="Y", f="V", g="T", h="H", i="I", l="N", m="O", n="L", o="M", s="A", t="C",
         u="B", v="E")
R1877 = dict(R, k="P", x="G")
R1879 = dict(R, j="P", x="X", r="D")
R1880 = dict(R, r="D")
ANON = dict(a="S", b="P", d="I", e="N", g="T", h="R", i="O", j="U", k="V", l="E", n="C", p="M", r="A", s="L",
            t="D", v="G", x="J")


def sub(t, key):
    return "".join(key.get(c.lower(), "?") if c.isalpha() else c for c in t)


print(" ".join(caesar25(w, 9) for w in "Fyec jfni myedn mn vyz Fnxni vj6mz ben djzdkyed jzbnc xyec zyeb mnbxrnbn fyzc JUKnbd".split()))
print(" ".join(atbash25(w) for w in "nqs uf f hzhumulf zttuxf lu g'zxrufu j julgu z f zef j'zhf nelvq".split()))
print(atbash25("zfkqfkepkehg"))
print(mageroliputy("Urstima arjgj nmjdorzszgj zrngczcg l dzlgclpira ur eromcta bpslmkp ilsyrw wtsimiga dr Clgblg szgsc"))
print(sub("Uml lvclm bfvn nvcf mdsxvsf vt Bevc rygf vlsy ckmagbxsn", R1877))
print(sub("jaicr vbxus ilcui vljsc blsoi vlbio magvn", R1879))
print(sub("cmbhs igevg sombac vgvoi nvusi cvac gsrmav", R1880))
print(sub("El bjd sjglh rkln kij br hlbieala tlpretl elnhd bsj pleaievl gijxijh rtdlj", ANON))
