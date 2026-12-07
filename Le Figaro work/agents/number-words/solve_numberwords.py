"""Mechanical decryption of the number-word ads read in the number-words cluster (2026-12-07).

1) "2 (1898)" family, heading rule: each letter = its alphabet position (A=1) + (h - 1), where h is the heading
   number of the ad (the heading is itself the cipher number of A). 18980917: h=5 (A=5); 18990223: h=3 (A=3).
   Spaces separate the numbers of a word; colons / full stops separate words.
2) "Souci" family (1875): fixed table of numbers, dots join the letters of a word, dashes / commas / clear words
   separate words.
"""
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def heading_shift(ct):
    """2 (1898) family: heading number h = cipher of A; letter = A26[n - h]."""
    head, body = ct.split(".", 1)
    h = int(head)
    out = []
    for tok in re.split(r"(\s*[:.]\s*)", body.strip()):
        if re.fullmatch(r"\s*[:.]\s*", tok) or not tok.strip():
            out.append(tok)
            continue
        out.append("".join(A26[int(n) - h] for n in tok.split()))
    return f"{head}.", "".join(out)


SOUCI = {0: "R", 1: "E", 2: "M", 3: "U", 4: "A", 5: "S", 7: "I", 8: "T", 9: "N",
         11: "P", 13: "V", 17: "Q", 20: "C", 24: "D"}   # 6, 28, 57 unresolved


def souci(ct):
    def rep(m):
        nums = [int(x) for x in m.group(0).split(".")]
        return "".join(SOUCI.get(n, "?") for n in nums)
    return re.sub(r"\d+(?:\.\d+)*", rep, ct)


if __name__ == "__main__":
    for ref, ct in [("18980917", "5. 24 : 19 25 6 : 17 9. 24 25 9. 13 17 20 : 26 : 13 18 23 13."),
                    ("18990223", "3. 18 14 7 23 20 7. 3 24 : 22 : 22 3. 5 10 7 20 11 22 : 21 17 23")]:
        print(ref, *heading_shift(ct))
    for ref, ct in [("18750923-5", "5. 1.0.4.7 — 11.4.0.7 — 13.1.9.24.0.1.24.7 — 1.20.0.7 — 5.3.7 — "
                                   "7.9.17.3.7.1.8 — 24.3.9.1 — 57.1 — 28 — 8.4.7.2.1."),
                    ("18750826-Souci", "SOUCI. — Etais 24.3.9.1, quand lettre arrivée, ma réponse arrivée trop "
                                       "tard pour être remise 5.3.7 — 11.57.1.5.7.1.0, j'écris 11.4.0—6.13.1.0, "
                                       "quand viens-tu? t'aime.")]:
        print(ref, souci(ct))
