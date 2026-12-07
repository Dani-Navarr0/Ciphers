"""Skeptic tests for the 'Simple keys' family (18841009-K4, 18840407-K2K, 18810818, 18810618-83).
Run: C:\\Python314\\python.exe tests.py [part]"""
import itertools, random, re, sys, time, unicodedata
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
sys.stdout.reconfigure(encoding="utf-8")
D = r"C:\Users\daniel.navarro\Documents\Cipher-Cracker-Toolkit-CCT-\Dictionaries"
AZ = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def strip(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def load(lang):
    out = set()
    for x in open(D + "\\" + lang + ".txt", encoding="utf-8", errors="replace"):
        x = strip(x.strip()).upper()
        if x.isalpha():
            out.add(x)
    return out


def pattern_candidates(tok, words, clear_upper=True):
    """Words matching a token: letters fixed (clear), digits = unknowns (same digit same letter,
    different digits different letters)."""
    n = len(tok)
    res = []
    for w in words:
        if len(w) != n:
            continue
        m = {}
        ok = True
        for c, p in zip(tok, w):
            if c.isdigit():
                if c in m and m[c] != p:
                    ok = False; break
                m[c] = p
            elif c.upper() != p:
                ok = False; break
        if ok and len(set(m.values())) == len(m):
            res.append((w, m))
    return res


def join(cands_list):
    sols = [({}, [])]
    for cands in cands_list:
        new = []
        for m0, ws in sols:
            for w, m in cands:
                mm = dict(m0)
                ok = True
                for k, v in m.items():
                    if k in mm and mm[k] != v:
                        ok = False; break
                    mm[k] = v
                if ok and len(set(mm.values())) == len(mm):
                    new.append((mm, ws + [w]))
        sols = new
    return sols


part = sys.argv[1] if len(sys.argv) > 1 else "all"

if part in ("rab", "all"):
    print("=== Rab: every injective digit->letter map making all 3 tokens dictionary words ===")
    for lang in ["french", "english", "italian", "spanish"]:
        W = load(lang)
        toks = ["c48f318c2", "1372", "t45j459s"]
        cl = [pattern_candidates(t, W) for t in toks]
        print(lang, "candidates per token:", [len(c) for c in cl], [[w for w, _ in c][:8] for c in cl])
        sols = join(cl)
        print("  joint solutions:", len(sols))
        for m, ws in sols[:10]:
            print("   ", ws, dict(sorted(m.items())))

if part in ("k2k", "all"):
    print("=== K2K: each token alone, digits free (any letters), in 4 dictionaries ===")
    toks = ["q72n3s", "g3n3s", "t2nch", "d5v4r3rt5", "f57", "3mb42s5", "er27"]
    for lang in ["spanish", "italian", "portuguese", "french"]:
        W = load(lang)
        for t in toks:
            c = pattern_candidates(t, W)
            print(lang, t, len(c), [w for w, _ in c][:12])
    print("--- all 5! vowel permutations of digits 2 3 4 5 7: decryptions of the first sentence")
    for perm in itertools.permutations("AEIOU"):
        m = dict(zip("23457", perm))
        s = " ".join("".join(m.get(c, c.upper()) for c in w) for w in toks[:4])
        if "DEVORARTE" in s or perm == tuple("AEIOU"):
            print(perm, s)

if part in ("it", "all"):
    import figlib as F
    ct = "78d3hg. o4c4. b38. 82ge8h8. 5x738. 7gbde8. f4bde4. 1368eg. f808hg.4. b8eh423. h3. b8c2g. xc. 0873g. h."
    ctn = ct.replace("o4c4", "04c4")
    IT = load("italian")
    print("=== 83: real ciphertext vs letter-shuffled controls, Italian annealer 3 x 400k ===")
    t0 = time.time()

    def run(text, label):
        best = F.solve([text], language="italian", homophonic=False, passes=3, steps=400_000)
        fit, key, plains, alpha = best[0]
        lay = F.lay_over([text], plains)[0]
        words = re.findall(r"[A-Z]+", lay.upper())
        hit = sum(len(w) for w in words if w in IT and len(w) >= 2)
        tot = sum(len(w) for w in words)
        print("%-10s fit=%7.1f dictletters=%d/%d  %s" % (label, fit, hit, tot, lay))

    run(ctn, "real")
    syms = [c for c in ctn if c.isalnum()]
    for s in range(3):
        rnd = random.Random(s)
        sh = syms[:]
        rnd.shuffle(sh)
        it = iter(sh)
        shuffled = "".join(next(it) if c.isalnum() else c for c in ctn)
        run(shuffled, "shuffle%d" % s)
    print("time %.1fs" % (time.time() - t0))

if part in ("k4", "all"):
    import figlib as F
    ct = "t675e4 6 m'i5285 r 25 u2 5d8486t e5w6ou n5 e2 c32m5w68e e5t 40w6m4e5t 50 w34u285 g587.55. U30 h538h5t."
    print("=== K4: annealer from scratch (French, simple substitution, case-insensitive) ===")
    t0 = time.time()
    best = F.solve([ct], language="french", homophonic=False, passes=3, steps=500_000, seed=11)
    for fit, key, plains, alpha in best:
        print("%7.1f %s" % (fit, F.lay_over([ct], plains)[0]))
        print("   ", F.key_table(alpha, key))
    print("--- letter shift alternatives with the claimed digit values")
    dig = dict(zip("02345678", "NUOIEAMR"))
    for sh in [-2, -1, 0, 1, 2]:
        out = "".join(dig[c] if c.isdigit() else (AZ[(AZ.index(c.upper()) + sh) % 26] if c.isalpha() else c) for c in ct)
        print(sh, out)
    print("time %.1fs" % (time.time() - t0))
