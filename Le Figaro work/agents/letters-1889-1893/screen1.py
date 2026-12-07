"""Per-word screens for the letters-1889-1893 cluster.
For each enciphered token: Caesar (26, 25 no W), Atbash/Beaufort (k - c), progressive shifts
(shift s + d*i within the word), and print transforms that give dictionary words."""
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"

ADS = {
    "18900619-GEO": "Rhjexjx oyuunvnxd Sndjddnmc Dyedjdyr",
    "18900727-KET": "Yvfsky anx kf ruqm kisse",
    "18911030-COCO": "htjpqbsqhedrxyjt vhpltithps gksdt ieyvdt lyjhtjpschtrxthyt",
    "18920908-43": "Fgtnkpi",
    "18921103-Marion": "Korqtivg quiwort nkdiq",
    "18921216-Violette": "Tivg qwort",
    "18930608-EVA": "Zuy quwn suprymxzwy czndyty",
    "18930610-Mimi": "Kv givg cx cvkg driu r gc cvm kru ai v elzk",
    "18930805-DOS": "Imp pmvyr tgafv",
    "18930913-TRE": "Pnfjgpdjrc ll ajvcam aaayngu zbktp",
    "18930919-TRE": "yxp rmqxm ipjdp ufxqcnaq vhlrqi",
    "18931013-JT": "nlfxsvilmh",
    "18931030-JS": "rqvuvr dqmkvn",
    "18900130-F21": "kiliqbgoiq",
    "MV": "Korqtivg quiwort nkdiq Tivg qwort",
    "TRE2": "Pnfjgpdjrc ll ajvcam aaayngu zbktp yxp rmqxm ipjdp ufxqcnaq vhlrqi",
}

W = F.words()


def tr(word, alpha, f):
    out = []
    n = len(alpha)
    for i, ch in enumerate(word.upper()):
        if ch not in alpha:
            return None
        out.append(alpha[f(alpha.index(ch), i) % n])
    return "".join(out)


def transforms(alpha):
    n = len(alpha)
    tag = str(n)
    for s in range(n):
        yield f"caesar{tag} -{s}", (lambda c, i, s=s: c - s)
        yield f"beaufort{tag} {s}-c", (lambda c, i, s=s: s - c)
        for d in (1, -1, 2, -2):
            yield f"prog{tag} -({s}+{d}i)", (lambda c, i, s=s, d=d: c - s - d * i)


if __name__ == "__main__":
  for ref, toks in ADS.items():
    print("==", ref)
    for w in toks.split():
        hits = []
        for alpha in (A26, A25):
            for name, f in transforms(alpha):
                p = tr(w, alpha, f)
                if p and len(p) >= 2 and p in W:
                    hits.append(f"{p}({name})")
        print(f"  {w}: {' '.join(hits[:40])}")
