"""Apply every known family key (and K4's new key) to every ad of the cluster; print decodes with
5-gram score and word coverage so a human can scan them."""
import sys, re, string
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
sys.stdout.reconfigure(encoding="utf-8")
import figlib as F

REFS = "18760902-Jean 18800910-F5 18810409-Favte 18810517 18810607-8 18810618-83 18810818 18821026 18830607 18840407-K2K 18841009-K4 18850115-LEON 18860127-U 18860323-JUIN".split()
AZ = string.ascii_uppercase


def from_plain_cipher(plain, cipher):
    """dict cipher symbol -> plain letter."""
    return {c: p for p, c in zip(plain, cipher)}


def shift_letters(k, exclude=""):
    """cipher letter = plain letter shifted by k (26 letters); returns cipher->plain for lower case."""
    d = {}
    for i, p in enumerate(AZ):
        if p in exclude:
            continue
        c = AZ[(i + k) % 26].lower()
        d.setdefault(c, p)
    return d


KEYS = {}
KEYS["onewriter"] = from_plain_cipher(AZ, "7 1 3 4 6 2 a m 5 n d 0 8 c r b s e t f p j h l g k".split())
KEYS["47-2F"] = from_plain_cipher(AZ, "4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q".split())
KEYS["LC15"] = from_plain_cipher("ABCDEFGHIJLMNOPQRSTUVXZ", "3 s h p m 4 b r 7 u 2 y g t 8 a 6 0 9 d 5 q n".split())
KEYS["LC15"]["o"] = "S"; KEYS["LC15"]["i"] = "U"; KEYS["LC15"]["1"] = "E"
KEYS["NDJ"] = dict(zip("1234567890ndj", "ELNCIUDOBRAMS"))
KEYS["Rletters"] = from_plain_cipher("ABCDEGHILMNOPRSTUVXY", "s u t r v x h i n o l m k a c g b f x d".split())
KEYS["Louis"] = from_plain_cipher("ABCDEFGHIJKLMNOPQRSTUVWZ", "o 9 8 7 6 5 4 3 2 1 0 m l k j i h g f e d c b q".split())
KEYS["MI"] = from_plain_cipher(AZ, "r q p o n m l k j i h g f e d c b 9 8 7 6 5 4 3 2 1".split())
KEYS["Berthe"] = from_plain_cipher("ABCDEFGHIJLMNOPQRSTUVYZ", "l k n f h j o p q e x u g i v y c d b s r t z".split())
# B family: L M N R S A E I O U -> 1..0, other letters unchanged
d = {c.lower(): c for c in AZ}; d.update(dict(zip("1234567890", "LMNRSAEIOU"))); KEYS["B"] = d
d = {c.lower(): c for c in AZ}; d.update(dict(zip("0123456789", "LTISANEROU"))); KEYS["LRG"] = d
d = {c.lower(): c for c in AZ}; d.update(dict(zip("0123456789", "LTISANERUO"))); KEYS["LRG82"] = d
# Lili: AEIOUN -> 1 2 3 4 5 0, other letters -> next letter
d = shift_letters(1, "AEIOUN"); d.update(dict(zip("123450", "AEIOUN"))); KEYS["Lili"] = d
d = shift_letters(-1, "AEIOU"); d.update(dict(zip("12345", "AEIOU"))); KEYS["222"] = d
# K4 (found here): A6 E5 I4 O3 U2 M7 R8 N0, other letters -> next letter
d = shift_letters(1, ""); d.update(dict(zip("65432780", "AEIOUMRN"))); KEYS["K4"] = d
# R family 1879 digit code is variable-length: handled separately
# Jane, 4747, 2(1898), CHERY are number keys: handled separately


def dec(ct, key):
    out = []
    for ch in ct:
        lo = ch.lower() if ch.isalpha() else ch
        if lo in key:
            out.append(key[lo])
        elif ch.isalpha():
            out.append(ch.lower())
        else:
            out.append(ch)
    return "".join(out)


if __name__ == "__main__":
    ads = {a["ref"]: a for a in F.ads(REFS)}
    for r in REFS:
        ct = ads[r]["ct"]
        print("=" * 100)
        print(r, ct)
        rows = []
        for name, key in KEYS.items():
            p = dec(ct, key)
            letters = re.sub("[^A-Z]", "", p)
            s = F.score(letters) if len(letters) > 5 else 0
            words = re.findall("[A-Z]{2,}", p)
            cov = sum(len(w) for w in words if F.is_word(w))
            rows.append((s, cov, name, p))
        rows.sort(reverse=True)
        for s, cov, name, p in rows[:5]:
            print("  %6.1f %3d %-10s %s" % (s, cov, name, p))
