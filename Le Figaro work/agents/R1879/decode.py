"""R1879 family decoder: variable-length digit code (prefix code with 0 as escape).

Single digits 1-9 = C D A H B O I F E
0 + digit 1-9     = G J L M N P Q R S   (alphabetical order of the remaining letters, K skipped)
00 + digit 1-9    = T U V (then X Y Z presumed: 004 005 006, unattested)
Word breaks as printed; clear words (towns, 'h', '1000') kept.
"""
import sys, json, re
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

SINGLE = dict(zip("123456789", "CDAHBOIFE"))
ZERO = dict(zip("123456789", "GJLMNPQRS"))
ZZERO = dict(zip("123456", "TUVXYZ"))


def dec_token(tok):
    """Decode one digit token; returns (text, ok). Unknown codes -> '?'."""
    out, i, ok = [], 0, True
    while i < len(tok):
        c = tok[i]
        if not c.isdigit():
            out.append(c.lower()); i += 1; continue
        if c != "0":
            out.append(SINGLE[c]); i += 1; continue
        if i + 1 < len(tok) and tok[i + 1] != "0":
            out.append(ZERO[tok[i + 1]]); i += 2; continue
        if i + 2 < len(tok) and tok[i + 1] == "0" and tok[i + 2] != "0":
            out.append(ZZERO.get(tok[i + 2], "?")); i += 3; ok &= tok[i - 1] in ZZERO; continue
        out.append("<" + tok[i:] + ">"); ok = False; break
    return "".join(out), ok


def dec_ad(ct):
    parts = []
    for tok in re.split(r"(\s+|[.,;:!—\-]+)", ct):
        if re.fullmatch(r"[0-9h\[\]?]+", tok or "") and any(ch.isdigit() for ch in tok):
            t, ok = dec_token(tok.replace("[?]", "?").replace("?", ""))
            parts.append(t + ("" if ok else "!"))
        else:
            parts.append(tok)
    return "".join(parts)


if __name__ == "__main__":
    refs = sys.argv[1:] or ["18790123-11", "18790130", "18790213", "18790227-9", "18790304", "18790306",
                            "18790311a", "18790313", "18790320", "18790328", "18790406", "18790424",
                            "18790502", "18790516", "18790625", "18790727", "18790812-SigneR",
                            "18790829-SigneR", "18791005-SigneR", "18781126"]
    for a in F.ads(refs):
        print(a["ref"], a["date"])
        print("  CT:", a["ct"])
        print("  PT:", dec_ad(a["ct"]))
