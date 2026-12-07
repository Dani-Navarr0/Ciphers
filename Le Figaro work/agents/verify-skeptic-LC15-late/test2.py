"""3. family-vocabulary coverage: tokens attested in the 14 solved L. C. 15 raw decryptions (hand-segmented,
listed below; NOT including words only proposed for the two target ads), DP max coverage of each decode,
real vs. 20000 shuffles of the ciphertext (same key).
4. control: family key applied to all other corpus ads (unsolved list), symbol compatibility + coverage + 5-gram."""
import sys, re, random
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
from common import KEY, body, dec, corp, TARGET

SOLVED_TOKENS = """TRISTE SANS VOUS NOUJOURS PLUS AIMEE MIL BAIS
LU LETTRE MERCI VAIS TRES BIEN TADORE
BENIS LETTES CONSOLENT VAIS BIEN TADORE
RECU LETTRES EXQUISES NAI PU ECRIRE VAIS BIEN REVENU PARIS TADORE BAI
ONCLE MORT SUIS SEUL ECRIVEZ VAIS BIEN MB
TRISTE VOUS AD TOUJ VB DES NOUV BAI
REC LET TAD VB MB REV BIENT PAR
ECRIV PAR AV VEND TAD VB MB REC LET
PART LUND CRAIGN PAS ECR TAD VB MB
REC LET PENS TOI TAD FOL VB MB
MERC LET AMI ADOR RENTR LUND PAR VB MB
LONG SEM TAD FOU REC LETT VB MB
AM ADOR TATT IMPAT QU JOI REC LET VB MB
TOUJ SOUFF CEP EST LUND DESOL TAD MB""".split()
LEX = {t: len(t) for t in set(SOLVED_TOKENS) if len(t) >= 2}
MAXL = max(map(len, LEX))


def cover(p):
    n = len(p)
    best = [0] * (n + 1)
    back = [None] * (n + 1)
    for i in range(1, n + 1):
        best[i], back[i] = best[i - 1], None
        for j in range(max(0, i - MAXL), i - 1):
            v = LEX.get(p[j:i])
            if v and best[j] + v > best[i]:
                best[i], back[i] = best[j] + v, j
    # reconstruct
    out, i = [], n
    while i > 0:
        if back[i] is None:
            out.append(p[i - 1].lower()); i -= 1
        else:
            out.append(p[back[i]:i]); i = back[i]
    return best[n] / n, " ".join(reversed(out))


if __name__ == "__main__":
    print("== 3. family-vocabulary coverage (fraction of plaintext letters covered by solved-ad tokens)")
    N = 20000
    for r in TARGET:
        b = body(corp[r]["ct"]).lower()
        real, seg = cover(dec(b))
        rnd = random.Random(2)
        lst = list(b)
        sc = []
        for _ in range(N):
            rnd.shuffle(lst)
            sc.append(cover(dec("".join(lst)))[0])
        ge = sum(1 for x in sc if x >= real)
        sc.sort()
        print(r, "real %.2f" % real, seg)
        print("   shuffles: median %.2f p99 %.2f max %.2f  n>=real %d/%d" % (sc[N // 2], sc[int(N * .99)], sc[-1], ge, N))

    print("\n== 4. control: family key on the other corpus ads")
    keyset = set(KEY)
    rows = []
    for ref, a in corp.items():
        if ref in TARGET:
            continue
        b = body(a["ct"])
        if len(b) < 15:
            continue
        low = b.lower()
        # only ads that look like this cipher type: mostly digits + lower-case letters
        if sum(c.isdigit() for c in low) < 0.15 * len(low):
            continue
        bad = sum(1 for c in low if c not in keyset)
        d = dec(low).replace("?", "")
        cv, seg = cover(d) if d else (0, "")
        rows.append((cv, bad, ref, F.score(d) if len(d) >= 5 else 0, seg))
    rows.sort(reverse=True)
    print("ads considered:", len(rows), " fully key-compatible (0 foreign symbols):", sum(1 for r in rows if r[1] == 0))
    for cv, bad, ref, s5, seg in rows[:15]:
        print("%.2f foreign=%d 5g=%.1f %s %s" % (cv, bad, s5, ref, seg[:90]))
    for r in TARGET:
        b = body(corp[r]["ct"]).lower()
        print("TARGET", r, "foreign=", sum(1 for c in b if c not in keyset), "cov %.2f" % cover(dec(b))[0])
