"""Independent mechanical check of the claimed decryption of Le Figaro ad 18800229.

Part 1: apply the claimed key (key_spec) to the corpus transcription and compare token by token
        with the claimed raw_decryption.
Part 2: independent word-pattern search (own code, CCT French word list, frequency-ordered):
        - strict one-to-one key over all 9 cipher words;
        - one-exception variants: each of the 35 enciphered symbol occurrences in turn is freed
          (may stand for any letter), to see whether the exception the solver chose (v of zv10989)
          is the only one that gives readings, and what those readings are.
Usage: C:\\Python314\\python.exe verify0229.py [N_WORDS]
"""
import json
import sys
import unicodedata

CORPUS = r"C:\Users\daniel.navarro\Documents\Figaro_work\corpus.json"
FRENCH = r"C:\Users\daniel.navarro\Documents\Cipher-Cracker-Toolkit-CCT-\Dictionaries\french.txt"

# ---------------- Part 1: apply claimed key ----------------
KEY = {"0": "N", "1": "E", "2": "C", "3": "G", "5": "A", "7": "I", "8": "O", "9": "T",
       "d": "U", "h": "R", "i": "V", "s": "M", "v": "H", "z": "B"}
CLAIM_RAW = "CHER ANGE, TOUT MON BONHEUR, MA VIE, A BIENTOT. T7jj."

ct = next(a["ct"] for a in json.load(open(CORPUS, encoding="utf-8")) if a["ref"] == "18800229")
print("corpus ct :", ct)

toks = ct.split(" ")
out = []
for i, t in enumerate(toks):
    if i == len(toks) - 1:                       # signature left as printed (key_spec)
        out.append(t)
        continue
    core = t.rstrip(",.")
    k = dict(KEY)
    if core == "zv10989":                        # key_spec exception: v -> I in this word only
        k["v"] = "I"
    dec = "".join(k[c] if c in k else ("<" + c + ">") for c in core)
    out.append(dec + t[len(core):])
mine = " ".join(out)
print("my decode :", mine)
print("claimed   :", CLAIM_RAW)
ct_toks, my_toks, cl_toks = ct.split(" "), mine.split(" "), CLAIM_RAW.split(" ")
print("token counts ct/mine/claim:", len(ct_toks), len(my_toks), len(cl_toks))
diff = 0
for a, b, c in zip(ct_toks, my_toks, cl_toks):
    flag = "OK" if b == c else "DIFF"
    diff += b != c
    print(f"  {a:12s} -> {b:12s} claim {c:12s} {flag}")
print("token differences:", diff)

# strict key (no exception) for reference
strict = " ".join("".join(KEY.get(c, c) for c in t) if i < len(toks) - 1 else t for i, t in enumerate(toks))
print("strict key, no exception:", strict)

# ---------------- Part 2: word-pattern search ----------------
N = int(sys.argv[1]) if len(sys.argv) > 1 else 30000


def norm(w):
    w = unicodedata.normalize("NFD", w)
    w = "".join(ch for ch in w if unicodedata.category(ch) != "Mn")
    return w.upper()


words = []
seen = set()
for line in open(FRENCH, encoding="utf-8"):
    w = norm(line.strip())
    if not w or not w.isalpha() or not all("A" <= ch <= "Z" for ch in w):
        continue
    if w not in seen:
        seen.add(w)
        words.append(w)
    if len(words) >= N:
        break
print(f"\nword list: first {len(words)} distinct accent-free words of french.txt")

CW = [t.rstrip(",.") for t in toks[:-1]]        # 9 enciphered words
print("cipher words:", CW, "symbols:", sum(map(len, CW)))
bylen = {}
for w in words:
    bylen.setdefault(len(w), []).append(w)


def pattern_ok(cw, pw):
    m, r = {}, {}
    for c, p in zip(cw, pw):
        if m.setdefault(c, p) != p:
            return False
        if r.setdefault(p, c) != c:
            return False
    return True


def search(cwords, limit=100000):
    """cwords: list of lists of symbols (free symbols are unique strings starting with '#')."""
    cands = []
    for cw in cwords:
        fixed = [c for c in cw if not c.startswith("#")]
        lst = []
        for pw in bylen.get(len(cw), []):
            sub = [(c, p) for c, p in zip(cw, pw) if not c.startswith("#")]
            if pattern_ok([c for c, _ in sub], [p for _, p in sub]):
                lst.append(pw)
        cands.append(lst)
    sols = []

    def fits(cw, pw, m, r):
        for c, p in zip(cw, pw):
            if c.startswith("#"):
                continue
            mc = m.get(c)
            if mc is not None and mc != p:
                return False
            rp = r.get(p)
            if rp is not None and rp != c:
                return False
        return True

    def rec(domains, m, r, chosen):
        # dynamic ordering with forward checking: domains already filtered by the parent's mapping
        if len(sols) >= limit:
            return
        if not domains:
            sols.append([chosen[i] for i in range(len(cwords))])
            return
        newdom = {}
        best_i = None
        for i, dom in domains.items():
            l = [pw for pw in dom if fits(cwords[i], pw, m, r)]
            if not l:
                return
            newdom[i] = l
            # long words first (they constrain most), then fewest candidates
            if best_i is None or (len(cwords[i]) < 4, len(l)) < (len(cwords[best_i]) < 4, len(newdom[best_i])):
                best_i = i
        best_l = newdom.pop(best_i)
        rest = newdom
        cw = cwords[best_i]
        for pw in best_l:
            m2, r2 = dict(m), dict(r)
            ok = True
            for c, p in zip(cw, pw):
                if c.startswith("#"):
                    continue
                if m2.setdefault(c, p) != p or r2.setdefault(p, c) != c:
                    ok = False
                    break
            if ok:
                chosen[best_i] = pw
                rec(rest, m2, r2, chosen)
        chosen.pop(best_i, None)

    rec({i: cands[i] for i in range(len(cwords))}, {}, {}, {})
    return sols


base = [list(w) for w in CW]
s0 = search(base)
print(f"\nSTRICT one-to-one: {len(s0)} readings")
for s in s0[:10]:
    print("   ", " ".join(s))

print("\nONE FREED OCCURRENCE (each of the enciphered symbols in turn):")
total = 0
summary = []
for wi, w in enumerate(CW):
    for pi in range(len(w)):
        cw = [list(x) for x in CW]
        cw[wi][pi] = f"#{wi}_{pi}"
        sols = search(cw)
        total += 1
        if sols:
            skel = {}
            for s in sols:
                key = " ".join(s[j] for j in (0, 1, 2, 4, 8))   # 2v1h 5031 98d9 z80v1dh zv10989
                skel[key] = skel.get(key, 0) + 1
            summary.append((w, pi, w[pi], len(sols), skel))
            print(f"  free {w}[{pi}]='{w[pi]}': {len(sols)} readings; skeletons (words 1,2,3,5,9): {skel}")
            for s in sols[:6]:
                print("       ", " ".join(s))
print(f"variants tried: {total}; variants with any reading: {len(summary)}")
