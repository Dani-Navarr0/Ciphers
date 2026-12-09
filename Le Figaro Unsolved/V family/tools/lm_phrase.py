"""Phrase-level language-model decoding of the V and P codes (hypothesis generator, NOT a verified solution).

Extends lm_decode.py: a code word may stand for a PHRASE (a frequent 1-4 word formula of the decrypted Figaro
corpus), the P series is parsed like V (page syllable + numbered consonant), and P and V can be decoded jointly
under a page mapping M (P page -> V page) that makes (page, entry) one shared meaning in both series.

python -I lm_phrase.py --text v|p|pv [--map identity|random:K|"aba=lar,aca=dri,..."] [--lam L]
                       [--restarts N] [--steps S] [--seed K] [--out name]
python -I lm_phrase.py --control Jean 1896 [--lam L] ...     (phrase-coded control on a known couple)"""
import argparse
import collections
import datetime as dt
import json
import math
import os
import random
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lm_decode as L  # noqa: E402
import phr_c  # noqa: E402

HERE = L.HERE
USE_C = True   # C annealer (phr_anneal.c); --py selects the Python one
INNER = {"restarts": 6, "steps": 100000, "sweeps": 3}


def run_anneal(ads, lm, cands, restarts, steps, seed, lam, keymap=None, log=print):
    if USE_C:
        return phr_c.anneal_c(ads, lm, cands, restarts, steps, seed, lam, keymap, log=log)
    return anneal_phrase(ads, lm, cands, restarts, steps, seed, lam, keymap, log=log or (lambda s: None))
CONS = L.CONS
V_PAGES = ["lar", "dri", "fra", "fle", "gal", "des", "mi", "nu", "ru", "du", "er", "es", "ga", "to", "ce", "co", "da",
           "or", "ar"]
P_PAGES = {  # P page -> regex giving the entry consonant in group 1
    "a": r"a([bcgmv])(?:at|hat|ar|as|al|ant)",          # abat achat agar amas aval avant avar (first words)
    "aba": r"aba([dgl])o", "aca": r"ac?ca([mpr])o(?:rais)?", "adi": r"adi([tv])o", "gu": r"gu([rtvx])o",
    "re": r"re([mtv])an", "ca": r"ca([rt])on|ca(m)|ca(f)ou|ca(r)ne", "co": r"co([blrs])(?:ro|mo|no|io)",
    "do": r"do([rc])a", "e": r"e([plv])(?:ir|vir|in)", "i": r"i([vtzb])(?:o|a|is)", "la": r"la(m)o",
    "le": r"le(m)on", "fo": r"fo(r)a", "de": r"de(b)a",
}
P_CLEAR = {"dont": "dont", "av": "avec", "bes": "besoin", "esp": "espoir", "casa": "casa", "obtenu": "obtenu",
           "renseign": "renseignements", "ton": "ton", "exact": "exactement", "fait": "fait", "m": "mon",
           "bon": "bon", "meil": "meilleur", "que": "que", "jam": "jamais", "part": "part", "tout": "tout",
           "merci": "merci", "ensemble": "ensemble", "unis": "unis", "par": "par", "inalt": "inalterable",
           "aff": "affection", "mais": "mais", "prefererais": "prefererais", "beaucoup": "beaucoup", "de": "de",
           "suis": "suis", "toujours": "toujours", "mille": "mille", "attends": "attends", "premier": "premier",
           "qui": "qui", "sera": "sera", "plus": "plus", "moment": "moment", "surtout": "surtout", "deux": "deux",
           "lettres": "lettres", "recues": "recues", "t": "te", "envoie": "envoie", "tendres": "tendres",
           "amit": "amities", "avant": "avant", "premiere": "premiere", "impression": "impression", "tres": "tres",
           "fav": "favorable", "dej": "deja", "pour": "pour", "avoir": "avoir", "auc": "aucun", "te": "te",
           "suppl": "supplie", "tacher": "tacher", "arr": "arranger", "autrem": "autrement", "renc": "rencontre",
           "des": "desire", "si": "si", "ard": "ardent", "me": "me", "b": "bien", "diff": "difficile",
           "souh": "souhaite", "suc": "succes", "du": "du", "pl": "plus", "prof": "profond", "c": "coeur",
           "reman": None, "sur": "sur", "proj": "projet", "am": "amour", "reve": "reve", "touj": "toujours",
           "impl": "implore", "souv": "souvenir", "et": "et", "exq": "exquise", "surpr": "surprise",
           "non": "non", "ai": "ai", "enc": "encore", "inv": "invite", "fr": "fr", "ds": "dans", "prob": "probable",
           "ou": "ou", "voudr": "voudrais", "tache": "tache", "prie": "prie", "pr": "pour", "att": "attends",
           "patienc": "patience", "ardem": "ardemment", "retour": "retour", "heur": "heureux", "rem": "remercie",
           "vis": "visite", "rep": "reponse", "quest": "question", "ma": "ma", "dern": "derniere", "l": "lettre",
           "un": "un", "peu": "peu", "imp": "impatience", "d": "de", "j": "je", "apr": "apres", "coll": "coll",
           "four": "four", "boule": "boule", "chanvre": "chanvre", "lemon": None, "cam": None}
SHIFT14 = {"sdagotk": ["grouchy"]}
WEEKDAY = L.WEEKDAY


def parse_v(text):
    """Tokens of one V ad: '@V:page:entry', '<num>', weekday, clear/shifted words, '<unk>'."""
    raw = re.findall(r"[A-Za-zÀ-ÿ']+", text)
    toks, first = [], True
    for t in raw:
        w = L.fold(t).replace("'", "")
        if w == "v":
            continue
        if w == "anodrilo":
            toks += ["<num>", "@V:dri:l"]
            first = False
            continue
        w = L.VARIANT.get(w, w)
        if re.fullmatch(r"a[bcdfgjklmnprstvxz]o", w):
            n = CONS.index(w[1]) + 1
            toks.append(WEEKDAY[n - 1] if first and n <= 7 else "<num>")
        elif re.fullmatch(r"ba[bcdfgjklmnprstvxz]o|be[bcdfgjklmnprstvxz]a|bi[bcdfgjklmnprstvxz]u"
                          r"|bo[bcdfgjklmnprstvxz]i|bign", w):
            toks.append("<num>")
        elif w in L.SHIFT6:
            toks += L.SHIFT6[w]
        elif w == "ezi":
            toks.append("@V:ezi:-")
        elif re.fullmatch(r"(ca|di)([bcdfgjklmnprstvxz])ro", w):
            m = re.fullmatch(r"(ca|di)([bcdfgjklmnprstvxz])ro", w)
            toks.append(f"@V:{m.group(1)}r:{m.group(2)}")
        else:
            m = None
            for p in sorted(V_PAGES, key=len, reverse=True):
                m = re.fullmatch(p + r"([bcdfgjklmnprstvxz])[aeiou]", w)
                if m:
                    toks.append(f"@V:{p}:{m.group(1)}")
                    break
            if not m:
                if w in L.CLEAR_EXPAND:
                    toks.append(L.CLEAR_EXPAND[w])
                elif (re.fullmatch(r"[a-z]+", w) and len(w) <= 2) or w in L.V_CLEAR_WORDS:
                    toks.append(w)
                else:
                    toks.append("<unk>")
        first = False
    return toks


def parse_p(text, date):
    raw = re.findall(r"[A-Za-zÀ-ÿ']+", text)
    toks, first = [], True
    for t in raw:
        w = L.fold(t).replace("'", "")
        if w in ("p", "c"):
            if w == "c" and toks:        # signature C. at the end; a lone c inside is "coeur"
                continue
            if w == "p" and first:
                continue
        if re.fullmatch(r"ba[bcdfgjklmnprstvxz]o|be[bcdfgjklmnprstvxz]a|bi[bcdfgjklmnprstvxz]u"
                        r"|bo[bcdfgjklmnprstvxz]i", w):
            toks.append("<num>")
            first = False
            continue
        if w in SHIFT14:
            toks += SHIFT14[w]
            first = False
            continue
        hit = None
        for page, rx in P_PAGES.items():
            m = re.fullmatch(rx, w)
            if m:
                entry = next(g for g in m.groups() if g)
                if page == "a":
                    n = CONS.index(entry) + 1
                    hit = WEEKDAY[n - 1] if first and n <= 7 else "<num>"
                else:
                    hit = f"@P:{page}:{entry}"
                break
        if hit is None:
            if w in P_CLEAR and P_CLEAR[w]:
                hit = P_CLEAR[w]
            elif w in P_CLEAR:
                hit = "<unk>"
            elif re.fullmatch(r"[a-z]{1,2}", w) or w in L.V_CLEAR_WORDS:
                hit = w if len(w) > 1 else "<unk>"
            else:
                hit = "<unk>"
        toks.append(hit)
        first = False
    return toks


def ads_v():
    out = []
    for line in open(os.path.join(HERE, "v_ads.txt"), encoding="utf-8"):
        ref, ct = line.rstrip("\n").split(" | ", 1)
        out.append((ref, parse_v(ct)))
    return out


def ads_p():
    out = []
    for line in open(os.path.join(HERE, "p_ads.txt"), encoding="utf-8"):
        ref, ct = line.rstrip("\n").split(" | ", 1)
        d = dt.date(int(ref[:4]), int(ref[4:6]), int(ref[6:8]))
        out.append((ref, parse_p(ct, d)))
    return out


# ------------------------------------------------------------------ phrase candidates

def phrase_candidates(sents, lm, clear_words, min_counts=(4, 8, 6, 5)):
    """Candidate meanings: unigrams and 2-4-grams of the corpus above the count thresholds, as tuples."""
    counts = collections.Counter()
    for s in sents:
        for n in (2, 3, 4):
            for i in range(len(s) - n + 1):
                g = tuple(s[i:i + n])
                if all(w != "<unk>" and w != "<num>" for w in g):
                    counts[g] += 1
    cands = [(w,) for w, n in lm.uni.items() if n >= min_counts[0] and w not in clear_words
             and not w.startswith("<") and w not in ("</s>", "unk") and len(w) >= 2]
    for g, n in counts.items():
        if n >= min_counts[len(g) - 1]:
            cands.append(g)
    weight = {c: (lm.uni[c[0]] if len(c) == 1 else counts[c] * len(c)) for c in cands}
    cands.sort(key=lambda c: -weight[c])
    return cands


def anneal_phrase(ads, lm, cands, restarts, steps, seed, lam, keymap=None, log=print):
    """ads: (ref, tokens) with code tokens '@S:page:entry'; keymap maps a code token to its shared meaning key
    (default identity). Returns (keys, results best first)."""
    keymap = keymap or {}
    key_of = lambda t: keymap.get(t, t)
    keys = sorted({key_of(t) for _, toks in ads for t in toks if t.startswith("@")})
    where = collections.defaultdict(set)
    for i, (_, toks) in enumerate(ads):
        for t in toks:
            if t.startswith("@"):
                where[key_of(t)].add(i)
    uni_cands = [c for c in cands if len(c) == 1]

    def ad_score(toks, assign):
        s = ["<s>"]
        extra = 0
        for t in toks:
            if t.startswith("@"):
                ph = assign[key_of(t)]
                s += list(ph)
                extra += len(ph) - 1
            else:
                s.append(t)
        s.append("</s>")
        total = lam * extra
        for a, b in zip(s, s[1:]):
            if a == "<unk>" or b == "<unk>":
                continue
            total += lm.logp(a, b)
        return total

    results = []
    for r in range(restarts):
        rng = random.Random(seed * 1000 + r)
        pool = uni_cands[:]
        rng.shuffle(pool)
        assign = {k: pool[i] for i, k in enumerate(keys)}
        used = set(assign.values())
        scores = [ad_score(toks, assign) for _, toks in ads]
        cur = sum(scores)
        best, best_assign = cur, dict(assign)
        t0, t1 = 3.0, 0.05
        for step in range(steps):
            T = t0 * (t1 / t0) ** (step / steps)
            k = rng.choice(keys)
            old = assign[k]
            if rng.random() < 0.3:
                k2 = rng.choice(keys)
                if k2 == k:
                    continue
                pairs = [(k, assign[k2]), (k2, old)]
            else:
                new = cands[int(rng.random() ** 2.5 * len(cands))]
                if new in used:
                    continue
                pairs = [(k, new)]
            touched = set()
            for kk, _ in pairs:
                touched |= where[kk]
            saved = {kk: assign[kk] for kk, _ in pairs}
            for kk, ww in pairs:
                assign[kk] = ww
            new_scores = {i: ad_score(ads[i][1], assign) for i in touched}
            delta = sum(new_scores[i] - scores[i] for i in touched)
            if delta >= 0 or rng.random() < math.exp(delta / T):
                for i, v in new_scores.items():
                    scores[i] = v
                cur += delta
                if len(pairs) == 1:
                    used.discard(old)
                    used.add(pairs[0][1])
                if cur > best:
                    best, best_assign = cur, dict(assign)
            else:
                for kk, ww in saved.items():
                    assign[kk] = ww
        results.append({"restart": r, "score": best, "assign": {k: " ".join(v) for k, v in best_assign.items()}})
        log(f"restart {r}: best {best:.1f}")
    results.sort(key=lambda x: -x["score"])
    return keys, results


# ------------------------------------------------------------------ page mapping P -> V

def make_keymap(mapping):
    """mapping: {P page: V page}. P tokens '@P:page:entry' with a mapped page share the key '@V:vpage:entry'."""
    km = {}
    for ppage, vpage in mapping.items():
        for e in CONS:
            km[f"@P:{ppage}:{e}"] = f"@V:{vpage}:{e}"
    return km


def search_mapping(ads, lm, cands, lam, seed, log, inner_restarts=None, inner_steps=None, sweeps=None):
    """Coordinate ascent over the mapping P page -> V page (or unshared): each candidate mapping is scored by an
    inner anneal with a fixed seed. Returns (best mapping, trace)."""
    inner_restarts = inner_restarts or INNER["restarts"]
    inner_steps = inner_steps or INNER["steps"]
    sweeps = sweeps or INNER["sweeps"]
    p_uses = collections.Counter(t.split(":")[1] for _, toks in ads for t in toks if t.startswith("@P:"))
    v_uses = collections.Counter(t.split(":")[1] for _, toks in ads for t in toks if t.startswith("@V:"))
    ppages = [p for p, _ in p_uses.most_common()]
    vpages = [v for v, n in v_uses.most_common() if n >= 3]

    def score(mapping):
        _, res = run_anneal(ads, lm, cands, inner_restarts, inner_steps, seed, lam, make_keymap(mapping),
                            log=None)
        return res[0]["score"]

    mapping, trace = {}, []
    cur = score(mapping)
    trace.append({"mapping": dict(mapping), "score": cur, "note": "identity"})
    log(f"identity (no sharing): {cur:.1f}")
    for sweep in range(sweeps):
        for p in ppages:
            best_opt, best_sc = mapping.get(p), cur
            for v in [None] + vpages:
                if v == mapping.get(p):
                    continue
                trial = {k: x for k, x in mapping.items() if k != p}
                if v is not None:
                    trial[p] = v
                sc = score(trial)
                trace.append({"mapping": dict(trial), "score": sc})
                if sc > best_sc:
                    best_opt, best_sc = v, sc
            if best_opt != mapping.get(p):
                if best_opt is None:
                    mapping.pop(p, None)
                else:
                    mapping[p] = best_opt
                cur = best_sc
                log(f"sweep {sweep} page {p} ({p_uses[p]} uses) -> {best_opt}: {cur:.1f}")
    return mapping, trace


def parse_mapping(spec, rng):
    ppages = [p for p in P_PAGES if p != "a"]
    if spec == "identity":
        return {}
    if spec.startswith("random:"):
        return {p: rng.choice(V_PAGES) for p in ppages}
    out = {}
    for item in spec.split(","):
        a, b = item.split("=")
        out[a.strip()] = b.strip()
    return out


# ------------------------------------------------------------------ control with phrase coding

def control(couple, year, lm_sents_fn, lam, restarts, steps, seed, log):
    rows = json.load(open(os.path.join(HERE, "decrypted.json"), encoding="utf-8"))
    held = [r for r in rows if re.search(couple, r["ref"]) and r["ref"].startswith(year)][:56]
    train_rows = [r for r in rows if not re.search(couple, r["ref"])]

    def toks_of(text):
        t = re.sub(r"\?[^?]*\?", " <unk> ", text).replace("[", "").replace("]", "")
        t = re.sub(r"\(\?\)", "", t)
        t = re.sub(r"^\s*[^-]{0,25}\s-\s", "", t)
        return ["<num>" if x.isdigit() else L.fold(x) for x in re.findall(r"[a-zA-ZÀ-ÿ]+|\d+", t)]

    train = [s for s in (toks_of(r["text"]) for r in train_rows) if len(s) >= 2]
    lm = L.Bigram(train)
    plain = [(r["ref"], toks_of(r["text"])) for r in held]
    # units: frequent 2-3-grams within the held-out ads become single units (greedy longest match)
    ng = collections.Counter()
    for _, t in plain:
        for n in (2, 3):
            for i in range(len(t) - n + 1):
                g = tuple(t[i:i + n])
                if all(w not in ("<unk>", "<num>") for w in g):
                    ng[g] += 1
    phrases = {g for g, n in ng.items() if n >= 3}
    units = []
    for ref, t in plain:
        u, i = [], 0
        while i < len(t):
            hit = None
            for n in (3, 2):
                g = tuple(t[i:i + n])
                if g in phrases:
                    hit = g
                    break
            if hit:
                u.append(hit)
                i += len(hit)
            else:
                u.append((t[i],))
                i += 1
        units.append((ref, u))
    clear = {"et", "de", "que", "mais", "avec", "pour", "tout", "toujours", "encore", "moi", "tu", "cher", "cheri",
             "merci", "seul", "un", "une", "en", "dans", "sur", "rien", "ce", "ces", "tous", "donc", "aussi", "meme",
             "a", "au", "je", "le", "la", "les", "des", "du", "ou", "<num>", "<unk>"}
    freq = collections.Counter(u for _, t in units for u in t if not (len(u) == 1 and (u[0] in clear or len(u[0]) < 2)))
    total = sum(len(t) for _, t in units)
    coded_types, coded_tokens = [], 0
    for u, n in freq.most_common():
        if coded_tokens / total >= 0.66 or len(coded_types) >= 102:
            break
        coded_types.append(u)
        coded_tokens += n
    label = {u: f"@C:c:{i}" for i, u in enumerate(coded_types)}
    truth = {v: k for k, v in label.items()}
    ads = [(ref, [label.get(u, u[0] if len(u) == 1 else None) for u in t]) for ref, t in units]
    ads = [(ref, [x if x is not None else "<unk>" for x in t]) for ref, t in ads]   # uncoded phrases: rare, drop
    nphr = sum(1 for u in coded_types if len(u) > 1)
    log(f"control {couple} {year}: {len(ads)} ads, {total} units; coded {coded_tokens} ({coded_tokens / total:.0%}) "
        f"in {len(coded_types)} types of which {nphr} are phrases; training {len(train)} ads")
    clear_words = {t for _, toks in ads for t in toks if not t.startswith("@") and not t.startswith("<")}
    cands = phrase_candidates(train, lm, clear_words)
    log(f"{len(cands)} candidates ({sum(1 for c in cands if len(c) > 1)} phrases); truths missing: "
        f"{sum(1 for u in coded_types if u not in set(cands))}")
    keys, results = run_anneal(ads, lm, cands, restarts, steps, seed, lam, log=None)
    uses = collections.Counter(t for _, toks in ads for t in toks if t.startswith("@"))
    tot = sum(uses.values())
    accs = [sum(uses[k] for k in keys if res["assign"][k] == " ".join(truth[k])) / tot for res in results]
    calib = collections.defaultdict(lambda: [0, 0])
    phr_ok = [0, 0]
    for k in keys:
        ms = collections.Counter(res["assign"][k] for res in results)
        m, n = ms.most_common(1)[0]
        ok = m == " ".join(truth[k])
        calib[min(n, 12)][0] += ok
        calib[min(n, 12)][1] += 1
        if len(truth[k]) > 1:
            phr_ok[0] += ok
            phr_ok[1] += 1
    log(f"lam={lam}: token accuracy best {accs[0]:.1%}, mean {sum(accs) / len(accs):.1%}, max {max(accs):.1%}; "
        f"phrase types right (modal) {phr_ok[0]}/{phr_ok[1]}")
    log("calibration: " + ", ".join(f"{n}{'+' if n == 12 else ''}:{calib[n][0]}/{calib[n][1]}" for n in sorted(calib)))
    return {"couple": couple, "year": year, "lam": lam, "accs": accs, "calib": {str(k): v for k, v in calib.items()},
            "phrase_types": phr_ok}


# ------------------------------------------------------------------ main

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--text", default="v")
    ap.add_argument("--map", default="identity")
    ap.add_argument("--lam", type=float, default=0.0)
    ap.add_argument("--restarts", type=int, default=24)
    ap.add_argument("--steps", type=int, default=300000)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--out", default="")
    ap.add_argument("--control", nargs=2)
    ap.add_argument("--py", action="store_true", help="use the Python annealer instead of the C one")
    ap.add_argument("--inner", default="", help="search inner anneal: restarts,steps,sweeps (default 6,100000,3)")
    a = ap.parse_args()
    global USE_C
    USE_C = not a.py
    if a.inner:
        r_, s_, w_ = (int(x) for x in a.inner.split(","))
        INNER.update(restarts=r_, steps=s_, sweeps=w_)
    if a.control:
        res = control(a.control[0], a.control[1], None, a.lam, a.restarts, a.steps, a.seed, print)
        json.dump(res, open(os.path.join(HERE, a.out or f"phr_control_{a.control[0]}_{a.control[1]}_lam{a.lam}.json"),
                            "w", encoding="utf-8"), indent=0)
        return
    sents = L.corpus_sentences()
    lm = L.Bigram(sents)
    ads = []
    if "v" in a.text:
        ads += ads_v()
    if "p" in a.text:
        ads += ads_p()
    rng = random.Random(a.seed)
    clear_words = {t for _, toks in ads for t in toks if not t.startswith("@") and not t.startswith("<")}
    cands = phrase_candidates(sents, lm, clear_words)
    trace = None
    if a.map == "search":
        mapping, trace = search_mapping(ads, lm, cands, a.lam, a.seed, print)
        print("best mapping:", mapping)
    else:
        mapping = parse_mapping(a.map, rng)
    keymap = make_keymap(mapping)
    ncode = sum(1 for _, toks in ads for t in toks if t.startswith("@"))
    ntok = sum(len(toks) for _, toks in ads)
    print(f"text={a.text} map={mapping or 'identity'} lam={a.lam}: {len(ads)} ads, {ntok} tokens, {ncode} coded; "
          f"{len(cands)} candidates ({sum(1 for c in cands if len(c) > 1)} phrases)")
    keys, results = run_anneal(ads, lm, cands, a.restarts, a.steps, a.seed, a.lam, keymap, log=None)
    uses = collections.Counter(keymap.get(t, t) for _, toks in ads for t in toks if t.startswith("@"))
    out = {"text": a.text, "map": mapping, "lam": a.lam, "keys": keys, "results": results, "ads": ads,
           "uses": dict(uses), "search_trace": trace}
    name = a.out or f"phr_{a.text}_{a.map.replace(':', '').replace(',', '_').replace('=', '-')[:40]}_lam{a.lam}_s{a.seed}.json"
    json.dump(out, open(os.path.join(HERE, name), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print("best scores:", [round(r["score"]) for r in results[:5]])
    print("key (uses): modal meaning x count over restarts")
    for k in sorted(keys, key=lambda k: -uses[k])[:40]:
        ms = collections.Counter(res["assign"][k] for res in results)
        print(f"  {k:14} ({uses[k]:2}): " + ", ".join(f"{m}×{n}" for m, n in ms.most_common(3)))
    best = results[0]["assign"]
    print("best restart:")
    for ref, toks in ads[:10] + ads[-6:]:
        print("  " + ref[:12], " ".join(best[keymap.get(t, t)].upper() if t.startswith("@") else t for t in toks))


if __name__ == "__main__":
    main()
