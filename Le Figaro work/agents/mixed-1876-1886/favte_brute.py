"""18810409-Favte: letters by a shift (or reversed alphabet + shift), digits free; list readings in
which 3m, g3e3l and 1453cf are all French words."""
import sys, string, itertools
sys.stdout.reconfigure(encoding="utf-8")
D = r"C:\Users\daniel.navarro\Documents\Cipher-Cracker-Toolkit-CCT-\Dictionaries"
FR = set(x.strip().lower() for x in open(D + "\\french.txt", encoding="utf-8") if x.strip())
FR |= {"a", "y", "o"}
AZ = string.ascii_lowercase
for alpha in (AZ, AZ.replace("w", "")):
    n = len(alpha)
    for rev in (False, True):
        for k in range(n):
            def L(c):
                i = alpha.index(c)
                return alpha[((n - 1 - i) if rev else i) + k - (n if (((n - 1 - i) if rev else i) + k) >= n else 0)]
            for v3 in AZ:
                w2 = v3 + L("m")
                w5 = L("g") + v3 + L("e") + v3 + L("l")
                if w2 not in FR or w5 not in FR:
                    continue
                hits = []
                for a, b, c in itertools.product(AZ, repeat=3):
                    w6 = a + b + c + v3 + L("c") + L("f")
                    if w6 in FR:
                        hits.append(w6)
                print(n, "rev" if rev else "fwd", k, "3=" + v3, w2, w5, hits[:15])
