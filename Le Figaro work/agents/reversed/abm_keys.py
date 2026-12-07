"""Try every solved family key (cipher->plain) and simple structured keys on the two A B M digit ads,
forward and reversed. Prints the best-scoring readings (French and English 5-gram score)."""
import itertools
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

ADS = {"18820304-ABM": "3an1821d10x42172u6329", "18830830-ABM": "n4r1umea18s8n861a61803y"}
A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"

# plain -> cipher tables of solved families (single-symbol keys only)
FAM = {
    "one writer": dict(zip(A26, "7 1 3 4 6 2 a m 5 n d 0 8 c r b s e t f p j h l g k".split())),
    "47/2F": dict(zip(A26, "4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q".split())),
    "Berthe": dict(zip("ABCDEFGHIJLMNOPQRSTUVYZ", "l k n f h j o p q e x u g i v y c d b s r t z".split())),
    "MI": dict(zip(A26, "r q p o n m l k j i h g f e d c b 9 8 7 6 5 4 3 2 1".split())),
    "Louis": dict(zip("ABCDEFGHIJKLMNOPQRSTUVWZ", "o 9 8 7 6 5 4 3 2 1 0 m l k j i h g f e d c b q".split())),
    "222": dict(zip(A26, "1 a b c 2 e f g 3 i j k l m 4 o p q r s 5 u v w x y".split())),
    "Lili": dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXY", "1 c d e 2 g h i 3 k l m n 0 4 q r s t u 5 w x y z".split())),
}
# B family / LRG: digits for 10 letters, others unchanged
DIGIT_FAM = {
    "B": "LMNRSAEIOU",          # 1 2 3 4 5 6 7 8 9 0
    "LRG79": "LTISANEROU",      # 0..9
    "LRG82": "LTISANERUO",
}


def inv_family(name):
    pc = FAM[name]
    return {v: k for k, v in pc.items()}


def dec(ct, inv):
    return "".join(inv.get(c, "?") for c in ct)


def report(label, text):
    t = text.replace("?", "")
    fr, en = F.score(t, "french"), F.score(t, "english")
    return (max(fr, en), label, text, round(fr, 1), round(en, 1))


rows = []
for ref, ct in ADS.items():
    for rev in (False, True):
        c = ct[::-1] if rev else ct
        tag = f"{ref} {'rev' if rev else 'fwd'}"
        for name in FAM:
            rows.append(report(f"{tag} {name}", dec(c, inv_family(name))))
        for name, letters in DIGIT_FAM.items():
            digits = "1234567890" if name == "B" else "0123456789"
            inv = {d: l for d, l in zip(digits, letters)}
            rows.append(report(f"{tag} {name}", "".join(inv.get(ch, ch.upper()) for ch in c)))
        # numbers = letters A=1+k forward/backward on 26/25, letters Caesar j
        for alpha in (A26, A25):
            n = len(alpha)
            for k in range(-3, 4):
                for back in (False, True):
                    for j in range(n):
                        out = []
                        for ch in c:
                            if ch.isdigit():
                                v = int(ch) - k
                                idx = (n - v) if back else (v - 1)
                                out.append(alpha[idx % n])
                            else:
                                up = ch.upper()
                                out.append(alpha[(alpha.index(up) + j) % n] if up in alpha else "?")
                        rows.append(report(f"{tag} digit=pos{'-back' if back else ''}+{k} {n} letters C{j}", "".join(out)))
rows.sort(reverse=True)
for r in rows[:40]:
    print(r)
