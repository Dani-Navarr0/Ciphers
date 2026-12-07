"""R family skeptic test 2.
(a) Joint solve 1879+1880 WITHOUT 1877, carry the key to 1877.
(b) Null: shuffle the letters of 1877 (same frequencies), solve alone, carry key to the REAL 1879/1880;
    compare the transferred-text 5-gram score with the real 1877 solve's transfer.
Transfer score = mean French 5-gram log-score over windows of the transferred text with no unknown letter."""
import sys, time, random
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
import ngram_scoring as ng

T77 = "Uml lvclm bfvn nvcf mdsxvsf vt Bevc rygf vlsy ckmagbxsn"
T79 = "jaicr vbxus ilcui vljsc blsoi vlbio magvn"
T80 = "cmbhs igevg sombac vgvoi nvusi cvac gsrmav"

def letters(t):
    return "".join(c.lower() for c in t if c.isalpha())

def keydict(alphabet, key):
    return {alphabet[i].lower(): chr(65 + key[i]) for i in range(len(alphabet))}

def apply(t, kd):
    return "".join(kd.get(c, "?") for c in letters(t))

M = F.model("french")
def tscore(s):
    """mean 5-gram score over windows without '?', and number of such windows"""
    tot, n = 0, 0
    for i in range(len(s) - 4):
        w = s[i:i + 5]
        if "?" in w:
            continue
        codes = ng.text_to_codes(w)
        tot += ng.ngram_total(codes, M.scores, 5); n += 1
    return (tot / n if n else 0.0), n

t0 = time.time()
mode = sys.argv[1] if len(sys.argv) > 1 else "ab"
if "a" in mode:
    best = F.solve([T79, T80], language="french", passes=6, steps=1_500_000, letters_only=True, seed=7)
    print("== joint 1879+1880 without 1877 (%.0fs)" % (time.time() - t0))
    seen = set()
    for fit, key, plains, alphabet in best:
        s = " | ".join(plains)
        if s in seen:
            continue
        seen.add(s)
        kd = keydict(alphabet, key)
        print(f"  {fit:.0f} {s}  -> 1877: {apply(T77, kd)}")

if "b" in mode:
    nshuf = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    real = F.solve([T77], language="french", passes=4, steps=1_500_000, letters_only=True, seed=3)
    fit, key, plains, alphabet = real[0]
    kd = keydict(alphabet, key)
    a79, a80 = apply(T79, kd), apply(T80, kd)
    print("== REAL 1877 solve: %.0f %s" % (fit, plains[0]))
    print("   -> 1879 %s %s   1880 %s %s" % (a79, tscore(a79), a80, tscore(a80)))
    L = list(letters(T77))
    rng = random.Random(12345)
    for k in range(nshuf):
        rng.shuffle(L)
        s = "".join(L)
        res = F.solve([s], language="french", passes=4, steps=1_500_000, letters_only=True, seed=3)
        fit, key, plains, alphabet = res[0]
        kd = keydict(alphabet, key)
        a79, a80 = apply(T79, kd), apply(T80, kd)
        s79, s80 = tscore(a79), tscore(a80)
        print("  shuf%d %.0f %s -> 1879 %s %.1f/%d  1880 %s %.1f/%d  (%.0fs)" % (
            k, fit, plains[0], a79, s79[0], s79[1], a80, s80[0], s80[1], time.time() - t0))
