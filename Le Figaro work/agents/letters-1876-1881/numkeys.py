"""Try numeric keys given in the ads (Gronsfeld / Vigenere / Beaufort, 25 and 26 letters, both signs,
key restarting per word or running on)."""
from lib import *
import itertools

CASES = {
    "18771108-R": ("Uml lvclm bfvn nvcf mdsxvsf vt Bevc rygf vlsy ckmagbxsn", [[4]]),
    "18790814-R": ("jaicr vbxus ilcui vljsc blsoi vlbio magvn", [[2]]),
    "18801105-R": ("cmbhs igevg sombac vgvoi nvusi cvac gsrmav", [[3, 8, 9], [3], [8], [9], [3, 8], [8, 9], [3, 9]]),
    "18801016-J": ("Otqd vjzvbfvjvkp gntg pv wlgn vk klwvj xv ptgjv", [[1, 9, 9, 7, 9], [1, 9], [9, 9], [7, 9], [1,9,9,7]]),
    "18811007": ("Nljr sjvpla ladedm lmjdt sivqivqt vq lrjrcl", [[1, 7], [7, 1]]),
    "18810701-ANONYME": ("El bjd sjglh rkln kij br hlbieala tlpretl elnhd bsj pleaievl gijxijh rtdlj", [[3, 0, 1, 2], [3, 1, 2], [3, 0], [1, 2], [3], [1, 2, 3, 0]]),
    "18760305-V": ("Kavxouxy exou vs vz", [[1, 13, 6], [1, 1, 3, 6], [13], [6], [1]]),
}


def dec_word_list(words, key, alpha, mode, restart):
    out = []
    i = 0
    n = len(alpha)
    for w in words:
        if restart:
            i = 0
        s = ""
        for c in w.upper():
            if c not in alpha:
                s += "?"
                continue
            x = alpha.index(c)
            k = key[i % len(key)]
            if mode == "sub":
                p = (x - k) % n
            elif mode == "add":
                p = (x + k) % n
            else:  # beaufort
                p = (k - x) % n
            s += alpha[p]
            i += 1
        out.append(s)
    return out


for ref, (txt, keys) in CASES.items():
    words = txt.split()
    res = []
    for key in keys:
        # also try key extended to all rotations
        for rot in range(len(key)):
            k = key[rot:] + key[:rot]
            for alpha in (A26, A25):
                for mode in ("sub", "add", "beau"):
                    for restart in (False, True):
                        dec = dec_word_list(words, k, alpha, mode, restart)
                        sc = F.score("".join(dec))
                        nw = sum(1 for d in dec if len(d) > 1 and F.is_word(d))
                        res.append((sc, nw, f"{k} {len(alpha)} {mode} restart={restart}", " ".join(dec)))
    res.sort(key=lambda r: -r[0])
    print("==", ref)
    for r in res[:5]:
        print(f"  {r[0]:6.1f} {r[1]} {r[2]:40s} {r[3]}")
