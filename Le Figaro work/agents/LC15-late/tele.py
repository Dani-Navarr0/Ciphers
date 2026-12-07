"""Homophonic substitution annealer scored by a TELEGRAPHIC French lexicon:
plaintext = sequence of tokens, each a French word or an abbreviation (prefix) of one,
or a single letter (initial). Score = best segmentation log-probability (DP).
Plain alphabet: A-Z plus digraph symbols OU, EU (as in the old L. C. 15 key).

usage: python tele.py calib|new [restarts] [iters] [boost]
"""
import sys, math, random, re, time, collections

DICT = r"C:\Users\daniel.navarro\Documents\Cipher-Cracker-Toolkit-CCT-\Dictionaries\french.txt"
NTOP = 25000
ALPHA_ABBR = 0.35
MAXLEN = 12
HOMO = 6.0

LOVE = """je vous toi tu te t moi me mon ma mes ta tes ton adore adoree adores aime aimee aimes
baisers baiser mille lettre lettres recu recue ecrire ecrivez ecris ecrit lundi mardi mercredi jeudi
vendredi samedi dimanche triste tristesse malade souffrant souffrante attends attend attendre impatiemment
bientot revenu revenue reviens revenez paris demain toujours amour cheri cherie ami amie pense pensee pensees
heureux heureuse embrasse tendrement follement folle fou reponse rendez poste restante vais bien suis seul
seule sans plus merci tendres tendre baise baisers coeur desole desolee jamais encore partir pars parti part
rentre rentrer retour arrive arriverai arrivee ici venir viens venez voir revoir semaine soir matin jour jours
nuit oublie oublier pourquoi quand comment malheureux malheureuse ennui patience courage espoir espere""".split()
ELIS = ["l", "d", "j", "t", "n", "m", "s", "c", "qu"]


def norm(w):
    return w.upper()


def build_lex(boost=True):
    words = []
    with open(DICT, encoding="utf-8") as f:
        for i, line in enumerate(f):
            w = line.strip()
            if not w.isalpha():
                continue
            words.append(w.upper())
            if len(words) >= NTOP:
                break
    p = {}
    for r, w in enumerate(words):
        if len(w) == 1 and w not in ("A", "Y"):
            continue
        p[w] = p.get(w, 0) + 1.0 / (r + 20)
    if boost:
        for w in LOVE:
            p[w.upper()] = p.get(w.upper(), 0) + 1.0 / 200
    for e in ELIS:
        p[e.upper()] = p.get(e.upper(), 0) + 1.0 / 300
    Z = sum(p.values())
    for w in p:
        p[w] /= Z
    pref = collections.defaultdict(float)
    for w, q in p.items():
        for k in range(2, min(len(w), MAXLEN + 1)):
            pref[w[:k]] += q
    lex = {}
    keys = set(p) | set(pref)
    for x in keys:
        if len(x) > MAXLEN:
            continue
        v = (1 - ALPHA_ABBR) * p.get(x, 0.0) + ALPHA_ABBR * pref.get(x, 0.0)
        if v > 0:
            lex[x] = math.log(v)
    single = math.log(3e-5)
    for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        lex[c] = max(lex.get(c, -99), single)
    return lex


def dp(s, lex):
    n = len(s)
    best = [0.0] + [-1e18] * n
    back = [0] * (n + 1)
    for i in range(1, n + 1):
        bi = -1e18
        bj = 0
        for j in range(max(0, i - MAXLEN), i):
            v = lex.get(s[j:i])
            if v is not None:
                t = best[j] + v
                if t > bi:
                    bi, bj = t, j
        best[i] = bi
        back[i] = bj
    return best[n], back


def segment(s, lex):
    sc, back = dp(s, lex)
    out = []
    i = len(s)
    while i > 0:
        j = back[i]
        out.append(s[j:i])
        i = j
    return sc, " ".join(reversed(out))


PLAIN = [c for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"] + ["OU", "EU"]
# prior: discourage rare letters / digraphs
PRIOR = {c: 0.0 for c in PLAIN}
for c in "KWYXZ":
    PRIOR[c] = -3.0
PRIOR["OU"] = -1.0
PRIOR["EU"] = -2.0


def anneal(texts, lex, iters=60000, seed=0, fixed=None, T0=3.0, T1=0.2):
    rnd = random.Random(seed)
    syms = sorted(set("".join(texts)))
    sidx = {c: i for i, c in enumerate(syms)}
    enc = [[sidx[c] for c in t] for t in texts]
    occ = [[k for k, e in enumerate(enc) if i in e] for i in range(len(syms))]
    key = [rnd.randrange(len(PLAIN)) for _ in syms]
    fixed = fixed or {}
    for c, p in fixed.items():
        if c in sidx:
            key[sidx[c]] = PLAIN.index(p)

    def dec(e):
        return "".join(PLAIN[key[i]] for i in e)

    part = [dp(dec(e), lex)[0] for e in enc]
    prior = lambda: sum(PRIOR[PLAIN[k]] for k in key) - HOMO * (len(key) - len(set(key)))
    cur = sum(part) + prior()
    best = (cur, key[:])
    free = [i for i, c in enumerate(syms) if c not in fixed]
    for it in range(iters):
        T = T0 * (T1 / T0) ** (it / iters)
        i = rnd.choice(free)
        old = key[i]
        if rnd.random() < 0.3:
            j = rnd.choice(free)
            key[i], key[j] = key[j], key[i]
            ch = set(occ[i]) | set(occ[j])
        else:
            j = None
            key[i] = rnd.randrange(len(PLAIN))
            ch = set(occ[i])
        newpart = {k: dp(dec(enc[k]), lex)[0] for k in ch}
        new = sum(newpart.get(k, part[k]) for k in range(len(enc))) + prior()
        if new >= cur or rnd.random() < math.exp((new - cur) / T):
            cur = new
            for k, v in newpart.items():
                part[k] = v
            if cur > best[0]:
                best = (cur, key[:])
        else:
            if j is None:
                key[i] = old
            else:
                key[i], key[j] = key[j], key[i]
    return best, syms, enc


OLD_REFS = ["18800905-LC15", "18800912-LC15", "18800919-LC15", "18800926-LC15", "18801003-LC15",
            "18801019-LC15", "18801026-LC15", "18810424-LC15"]
NEW = {
    "18810816": "rianvmgitmrv4w3trtiuik;ao",
    "18810830": "tigik?etmrec2peivghwia;ac9vo",
    "18810918": "ontpn;zsq8eear9e25dw2?6ndtmeeivao",
    "18810928": "unpnz;tnzgitrianv?antdeivead4tao",
    "18811018": "w2o7l4t9b8eiv9otw4pasdde7btnte9vo",
    "18820702": "5uadliutdtync8wyremdwytwia6ivste3w3t",
}

if __name__ == "__main__":
    mode = sys.argv[1]
    R = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    iters = int(sys.argv[3]) if len(sys.argv) > 3 else 40000
    boost = (sys.argv[4] != "0") if len(sys.argv) > 4 else True
    lex = build_lex(boost)
    if mode == "calib":
        sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
        import figlib as F
        texts = []
        for a in F.ads(OLD_REFS):
            body = re.sub(r"^.*?15\.\s*(—\s*)?", "", a["ct"])
            texts.append(re.sub(r"[^A-Za-z0-9]", "", body).lower())
    else:
        texts = list(NEW.values())
        if "strip" in sys.argv:
            texts = [t.replace(";", "").replace("?", "") for t in texts]
    t0 = time.time()
    for r in range(R):
        (sc, key), syms, enc = anneal(texts, lex, iters=iters, seed=r)
        print(f"run {r} score {sc:.1f}  t={time.time() - t0:.0f}s")
        print("  key:", " ".join(f"{s}={PLAIN[k]}" for s, k in zip(syms, key)))
        for e in enc:
            p = "".join(PLAIN[key[i]] for i in e)
            print("   ", segment(p, lex)[1])
        sys.stdout.flush()
