"""Step 4: are code words that occur together closer in the codebook than chance?
(a) V itself: adjacent code-word pairs on the same stem (page) and their slot distance, vs a permutation null.
(b) Known-answer benchmark: decrypted Figaro ads encoded with (i) an alphabetical book, (ii) a book ordered by first
    use in the corpus (a crude phrase book), pages of 17; same statistic.
Usage: python cooc_test.py [v_ads.txt] [decrypted.json] [n_perm]"""
import os, re, sys, json, random, collections, unicodedata
sys.stdout.reconfigure(encoding="utf-8")
V = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] else os.path.join(os.path.dirname(os.path.abspath(__file__)), "v_ads.txt")
CORP = sys.argv[2] if len(sys.argv) > 2 and sys.argv[2] else os.path.join(os.path.dirname(os.path.abspath(__file__)), "decrypted.json")
NP = int(sys.argv[3]) if len(sys.argv) > 3 else 10000
CONS = "bcdfgjklmnprstvxz"
STEMS = ["lar", "dri", "fra", "fle", "gal", "des", "mi", "nu", "ru", "du", "er", "es", "ga", "to", "ce", "co", "da", "or", "ar"]
def parse(w):
    w = w.lower()
    if re.fullmatch(r"a[bcdfgjklmnprstvxz][oa]", w): return None            # numbers / weekdays: not content
    m = re.fullmatch(r"b([aeio])([bcdfgjklmnprstvxz])([aeiou])", w)
    if m and (m.group(1), m.group(3)) in {("a","o"),("e","a"),("i","u"),("o","i")}: return None  # dates
    m = re.fullmatch(r"(ca|di)([bcdfgjklmnprstvxz])ro", w)
    if m: return (m.group(1) + "r", CONS.index(m.group(2)))
    for s in sorted(STEMS, key=len, reverse=True):
        m = re.fullmatch(s + r"([bcdfgjklmnprstvxz])([aeiou])(s?)", w)
        if m: return (s, CONS.index(m.group(1)))
    return "CLEAR"
ads = []
for line in open(V, encoding="utf-8"):
    ref, ct = line.rstrip("\n").split(" | ", 1)
    toks = [t for t in re.findall(r"[A-Za-zÀ-ÿ']+", ct) if t.lower() != "v"]
    ads.append([parse(t) for t in toks])

def stats(seqs):
    """seqs: list of token lists; token = (page, slot) | 'CLEAR' | None. Adjacent = consecutive tokens, both coded."""
    same = tot = 0; dsum = 0
    for s in seqs:
        for a, b in zip(s, s[1:]):
            if isinstance(a, tuple) and isinstance(b, tuple):
                tot += 1
                if a[0] == b[0]: same += 1; dsum += abs(a[1] - b[1])
    return same, tot, (dsum / same if same else float("nan"))

def perm_test(seqs, n, rng):
    obs = stats(seqs)
    pos = [(i, j) for i, s in enumerate(seqs) for j, t in enumerate(s) if isinstance(t, tuple)]
    toks = [seqs[i][j] for i, j in pos]
    ge = 0; vals = []
    for _ in range(n):
        rng.shuffle(toks)
        S = [list(s) for s in seqs]
        for (i, j), t in zip(pos, toks): S[i][j] = t
        v = stats(S)[0]; vals.append(v); ge += v >= obs[0]
    return obs, sum(vals) / n, max(vals), (ge + 1) / (n + 1)

def slot_test(seqs, n, rng):
    """Keep every stem where it is; shuffle slot numbers among the tokens of the same stem. Statistic: mean |slot
    difference| over adjacent same-stem pairs (small = neighbouring entries used together)."""
    obs = stats(seqs)[2]
    by = collections.defaultdict(list)
    for i, s in enumerate(seqs):
        for j, t in enumerate(s):
            if isinstance(t, tuple): by[t[0]].append((i, j))
    le = 0; vals = []
    for _ in range(n):
        S = [list(s) for s in seqs]
        for st, ps in by.items():
            sl = [seqs[i][j][1] for i, j in ps]; rng.shuffle(sl)
            for (i, j), x in zip(ps, sl): S[i][j] = (st, x)
        v = stats(S)[2]; vals.append(v); le += v <= obs
    return obs, sum(vals) / n, (le + 1) / (n + 1)

rng = random.Random(1896)
print("== (a) V ads ==")
o, mean, mx, p = perm_test(ads, NP, rng)
print(f" adjacent code-word pairs: {o[1]}; on the same stem: {o[0]} ({o[0]/o[1]:.1%}); permutation null (tokens shuffled"
      f" over all code positions, {NP} perms): mean {mean:.1f}, max {mx}; p = {p:.5f}")
o2, m2, p2 = slot_test(ads, NP, rng)
print(f" mean |slot difference| of adjacent same-stem pairs: {o2:.2f}; null (slots shuffled within stem): {m2:.2f}; p(<=obs) = {p2:.4f}")

print("\n== (b) Known-answer benchmark: Figaro plaintexts coded with a 17-entry-page book ==")
def fold(s): return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")
texts = []
for ad in json.load(open(CORP, encoding="utf-8")):
    t = (ad.get("text") or "").replace("œ", "oe")
    ws = [fold(w) for w in re.findall(r"[A-Za-zÀ-ÿœ]+", t)]
    if len(ws) >= 5: texts.append(ws)
cnt = collections.Counter(w for ws in texts for w in ws)
first = {}
for ws in texts:
    for w in ws: first.setdefault(w, len(first))
for K in (150, 300):
    vocab = [w for w, _ in cnt.most_common(K)]
    for name, order in (("alphabetical", sorted(vocab)), ("first-use (phrase-like)", sorted(vocab, key=first.get))):
        idx = {w: i for i, w in enumerate(order)}
        seqs = [[(idx[w] // 17, idx[w] % 17) if w in idx else "CLEAR" for w in ws] for ws in texts]
        same, tot, d = stats(seqs)
        print(f" K={K:3} {name:24}: adjacent coded pairs {tot}, same page {same} ({same/tot:.1%}), mean |slot diff| {d:.2f}")
    # null for random page assignment of the same vocab
    order = vocab[:]; rng.shuffle(order); idx = {w: i for i, w in enumerate(order)}
    seqs = [[(idx[w] // 17, idx[w] % 17) if w in idx else "CLEAR" for w in ws] for ws in texts]
    same, tot, d = stats(seqs)
    print(f" K={K:3} {'random order':24}: adjacent coded pairs {tot}, same page {same} ({same/tot:.1%}), mean |slot diff| {d:.2f}")

print("\n== (c) Controls ==")
# V, distinct adjacent same-stem pair types only (removes the weight of repeated fixed phrases)
types = set()
for s in ads:
    for a, b in zip(s, s[1:]):
        if isinstance(a, tuple) and isinstance(b, tuple) and a[0] == b[0] and a != b: types.add((a, b))
obs_t = sum(abs(a[1] - b[1]) for a, b in types) / len(types)
by = collections.defaultdict(list)
for s in ads:
    for t in s:
        if isinstance(t, tuple): by[t[0]].append(t[1])
# null: two slots drawn independently from the stem's slot-usage distribution (distinct, as above)
ge = 0; vals = []
for _ in range(NP):
    tot = 0
    for a, b in types:
        sl = by[a[0]]
        x, y = rng.choice(sl), rng.choice(sl)
        while x == y: x, y = rng.choice(sl), rng.choice(sl)
        tot += abs(x - y)
    v = tot / len(types); vals.append(v); ge += v <= obs_t
print(f" V distinct same-stem adjacent pair types: {len(types)}; mean |slot diff| {obs_t:.2f}; null {sum(vals)/NP:.2f}; p(<=obs) = {(ge+1)/(NP+1):.4f}")
for a, b in sorted(types): print("   ", a[0] + CONS[a[1]], "->", b[0] + CONS[b[1]], abs(a[1] - b[1]))
# benchmark with the same slot-shuffle null
for K in (150,):
    vocab = [w for w, _ in cnt.most_common(K)]
    for name, order in (("alphabetical", sorted(vocab)), ("first-use (phrase-like)", sorted(vocab, key=first.get))):
        idx = {w: i for i, w in enumerate(order)}
        seqs = [[(idx[w] // 17, idx[w] % 17) if w in idx else "CLEAR" for w in ws] for ws in texts]
        o3, m3, p3 = slot_test(seqs, 200, rng)
        print(f" benchmark K={K} {name}: mean |slot diff| {o3:.2f}, null {m3:.2f}, p(<=obs) = {p3:.4f} (200 perms)")
