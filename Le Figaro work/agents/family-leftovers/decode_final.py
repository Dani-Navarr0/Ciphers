"""Mechanical decoders for the readings reported by the family-leftovers cluster.
18800229 (one-off digit+letter substitution, word breaks kept) and 18771108-R (R letters key)."""

# 18800229: cipher -> plain. v = H, except in the last word (BIENTOT) where v stands for I.
K0229 = {"0": "N", "1": "E", "2": "C", "3": "G", "5": "A", "7": "I", "8": "O", "9": "T",
         "d": "U", "h": "R", "i": "V", "s": "M", "v": "H", "z": "B"}
CT0229 = "2v1h 5031, 98d9 s80 z80v1dh, s5 i71, 5 zv10989. T7jj."


def dec0229(ct):
    body, sig = ct.rsplit(" ", 1)          # signature 'T7jj.' left as printed
    words = body.split(" ")
    out = []
    for w in words:
        if w.rstrip(",.").startswith("zv"):   # BIENTOT: v = I
            k = dict(K0229, v="I")
        else:
            k = K0229
        out.append("".join(k.get(c, c) for c in w))
    return " ".join(out) + " " + sig


# R letters key (cipher -> plain), 1877 variant: k = P, x = G; e, r, y unread.
KR1877 = dict(a="R", b="U", c="S", d="Y", f="V", g="T", h="H", i="I", k="P", l="N", m="O", n="L",
              o="M", s="A", t="C", u="B", v="E", x="G")
CTR = "R. 4. Uml, lvclm, bfvn, nvcf, mdsxvsf, vt, Bevc, rygf, vlsy, ckmagbxsn."


def decR(ct):
    head, body = ct[:6], ct[6:]
    return head + "".join(KR1877.get(c.lower(), "?") if c.isalpha() else c for c in body)


if __name__ == "__main__":
    print(dec0229(CT0229))
    print(decR(CTR))
