"""R family skeptic test 1: solve each R ad ALONE, then carry that key to the other ads.
Also score the claimed readings and look for a rule in the key."""
import sys, time
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

T77 = "Uml lvclm bfvn nvcf mdsxvsf vt Bevc rygf vlsy ckmagbxsn"
T79 = "jaicr vbxus ilcui vljsc blsoi vlbio magvn"
T80 = "cmbhs igevg sombac vgvoi nvusi cvac gsrmav"
TX = {"1877": T77, "1879": T79, "1880": T80}

def letters(t):
    return "".join(c.lower() for c in t if c.isalpha())

for k, t in TX.items():
    L = letters(t)
    print(k, "letters", len(L), "distinct", len(set(L)))

def keydict(alphabet, key):
    return {alphabet[i].lower(): chr(65 + key[i]) for i in range(len(alphabet))}

def apply(t, kd):
    return "".join(kd.get(c, "?") for c in letters(t))

t0 = time.time()
for name in ["1879", "1880", "1877"]:
    best = F.solve([TX[name]], language="french", homophonic=False, passes=8, steps=1_500_000,
                   letters_only=True, seed=101)
    print("\n== solve", name, "alone (8 passes) %.1fs" % (time.time() - t0))
    seen = set()
    for fit, key, plains, alphabet in best:
        if plains[0] in seen:
            continue
        seen.add(plains[0])
        kd = keydict(alphabet, key)
        others = {o: apply(TX[o], kd) for o in TX if o != name}
        print(f"  {fit:.0f} {plains[0]}   ->  " + "  ".join(f"{o}:{v}" for o, v in others.items()))

# claimed readings scored
for name, pt in [("1879", "PRISDEUXBAINSBIENPASUNAMIENUIMORTEL"),
                 ("1880", "SOUHAITSETAMOURSETEMILEBAISERSTADORE"),
                 ("1877", "BONNESNOUVELLESVOYAGEAVECUZESDZTVENAZSPORTUGAL")]:
    print("score", name, "%.1f" % F.score(pt), pt)
