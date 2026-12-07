"""R1879 family: reproduce every reading from the (scan-checked) transcription, and count the evidence.

Key (variable-length prefix code, '0' is the escape digit):
  1 C   2 D   3 A   4 (unattested)   5 B   6 O   7 I   8 F   9 E
  01 G  02 J  03 L  04 M  05 N  06 P  07 Q  08 R  09 S
  001 T 002 U 003 V   (004.. unattested)
Letters h and x are printed in clear inside enciphered words. Word breaks as printed, except where
the typesetter split one code word (spaces removed where marked with '+' below).
"""
import re
import sys

SINGLE = dict(zip("123456789", "CDAHBOIFE"))   # 4 -> H is a GUESS, never used in the ads
SINGLE["4"] = "?"
ZERO = dict(zip("123456789", "GJLMNPQRS"))
ZZERO = {"1": "T", "2": "U", "3": "V"}


def dec_word(tok):
    out, i = [], 0
    while i < len(tok):
        c = tok[i]
        if c.isalpha():
            out.append(c.upper()); i += 1
        elif c != "0":
            out.append(SINGLE[c]); i += 1
        elif tok[i + 1] != "0":
            out.append(ZERO[tok[i + 1]]); i += 2
        else:
            out.append(ZZERO.get(tok[i + 2], "<00%s>" % tok[i + 2])); i += 3
    return "".join(out)


# Text as printed on the scan (drop capitals joined to their word). '+' joins two printed groups
# that form one code word. Clear words are written in {braces}.
ADS = {
    "18790123-11": "{11. 22. 44. 66. 55. 88. 99. 77.00. 222. 444.} 089103304909 {. 444. Caen. R.}",
    "18790130": "029 04305+019 001909 03900308909 {Cherbourg R.}",
    "18790213": "{11 22 44 66 55 88} 9108709 0+37+03039 {R.}",
    "18790227-9": "910857 06309 03709 001600209 03909 0260020809 8701+30+86 0990837 09304927 {Le Mans R.}",
    "18790304": "0990837 0430827 3050190809 910870837 066090019 {. — R.}",
    "18790306": "00399520827 09304927 05305001909 089103304909 039001089 910870837 06600208 09304927 043001705 0019 5701909 {R.}",
    "18790311a": "02900227 09+001 508790021 9001 0890505909 {R.}",
    "18790313": "3030870039 003905208927 096708 097 05600200393002 9108709 5002889001 013089 0460020370509 {R.}",
    "18790320": "0033709 3 05305001909 04604905001 00108606 50898 0608909 00167 04703039 5370990809 3 02900227 {. R.}",
    "18790328": "910837 02900227 0033709 3 {Tours R.}",
    "18790406": "0990837 0430827 04727 003790509 066001908059 097x h900208909 9108709 560020801909 {. R.}",
    "18790424": "04909 0890108900109 29 04605 0970390519 9108709 03703039 04703039 53+70990809 87013086 02900227 {R.}",
    "18790502": "260505909 05600200390303909 0019 57019 8608001 9001 096002003905001 3 02900227 {. — R.}",
    "18790516": "002059 099002039 039001001089 08910029 003790520837 8705 02002705 9108709 03703039 {Lille R.}",
    "18790625": "0037905 030020527 080029 3052089 {1} 9002089 {R.}",
    "18790727": "{1000} 5370990809 029 890019 04308001h9 370499 {R.}",
    "18790812-SigneR": "9108709 05305001909 910870837 579050016001 {. — R.}",
    "18790829-SigneR": "2605059 093050019 {Caen} 7050779001 53709908 {R.}",
    "18791005-SigneR": "0430827 001086709 h900208909 080029 3052089 {. — R.}",
}
# 18790320: the scan shows a drop capital 0 followed by '0033709'; the drop capital is taken as a
# duplicate of the first digit (with it the word would start '000', which the code does not have).


def decode(text):
    out = []
    for part in re.split(r"(\{[^}]*\})", text):
        if part.startswith("{"):
            out.append(part[1:-1]); continue
        out.append(" ".join(dec_word(w.replace("+", "")) for w in part.split()))
    return " ".join(p for p in out if p).replace(" .", ".")


if __name__ == "__main__":
    total_sym = 0
    used = {}
    for ref, txt in ADS.items():
        print(f"{ref:17s} {decode(txt)}")
        for part in re.split(r"\{[^}]*\}", txt):
            for w in part.split():
                w = w.replace("+", "")
                i = 0
                while i < len(w):
                    if w[i].isalpha():
                        i += 1; continue
                    n = 1 if w[i] != "0" else (2 if w[i + 1] != "0" else 3)
                    used[w[i:i + n]] = used.get(w[i:i + n], 0) + 1
                    total_sym += 1
                    i += n
    print("\nenciphered symbols:", total_sym, " distinct codes:", len(used))
    print(sorted(used.items(), key=lambda kv: (len(kv[0]), kv[0])))
