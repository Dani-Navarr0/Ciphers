"""Word-level language-model decoding of the V code (hypothesis generator, NOT a verified solution).

A word bigram model (interpolated absolute discounting) is trained on the 2,877 decrypted Le Figaro plaintexts of
Didier Müller's database (decrypted.json, from fetch_db.py). Each V code word type is a latent variable that takes one French word
(injective: two code words never share a meaning). Clear words, the +6 shifted words, weekdays and numbers stay
fixed. Simulated annealing maximises the summed log-probability of the 56 ads; several restarts show which
meanings are stable.

python -I lm_decode.py [restarts] [steps] [seed]  -> lm_results.json + printed summary"""
import collections
import json
import math
import os
import random
import re
import sys
import unicodedata

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(globals().get("__file__", "lm_decode.py")))
RESTARTS = int(sys.argv[1]) if len(sys.argv) > 1 and __name__ == "__main__" else 8
STEPS = int(sys.argv[2]) if len(sys.argv) > 2 and __name__ == "__main__" else 200000
SEED = int(sys.argv[3]) if len(sys.argv) > 3 and __name__ == "__main__" else 1
CONS = "bcdfgjklmnprstvxz"
WEEKDAY = ["mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche", "lundi"]


def fold(w):
    w = unicodedata.normalize("NFD", w.lower())
    return "".join(c for c in w if unicodedata.category(c) != "Mn")


# ------------------------------------------------------------------ corpus and model

def corpus_sentences():
    rows = json.load(open(os.path.join(HERE, "decrypted.json"), encoding="utf-8"))
    out = []
    for r in rows:
        t = r["text"]
        t = re.sub(r"\?[^?]*\?", " <unk> ", t)                 # unreadable passages
        t = t.replace("[", "").replace("]", "")                 # keep the expansions as words
        t = re.sub(r"\(\?\)", "", t)
        t = re.sub(r"^\s*[^-]{0,25}\s-\s", "", t)              # drop the heading "XX - "
        toks = re.findall(r"[a-zA-ZÀ-ÿ]+|\d+", t)
        toks = ["<num>" if x.isdigit() else fold(x) for x in toks]
        if len(toks) >= 2:
            out.append(toks)
    return out


class Bigram:
    def __init__(self, sents, d=0.75):
        self.uni = collections.Counter()
        self.bi = collections.Counter()
        self.follow = collections.Counter()
        self.cont = collections.Counter()
        for s in sents:
            s = ["<s>"] + s + ["</s>"]
            self.uni.update(s[1:])
            for a, b in zip(s, s[1:]):
                if self.bi[(a, b)] == 0:
                    self.follow[a] += 1
                    self.cont[b] += 1
                self.bi[(a, b)] += 1
        self.ctx = collections.Counter()
        for (a, b), n in self.bi.items():
            self.ctx[a] += n
        self.d = d
        self.ntypes_bi = len(self.bi)
        self.V = len(self.uni) + 1
        self.cache = {}

    def p_cont(self, b):
        return (self.cont[b] + 0.5) / (self.ntypes_bi + 0.5 * self.V)

    def logp(self, a, b):
        key = (a, b)
        v = self.cache.get(key)
        if v is None:
            c = self.ctx[a]
            if c == 0:
                p = self.p_cont(b)
            else:
                p = max(self.bi[key] - self.d, 0) / c + self.d * self.follow[a] / c * self.p_cont(b)
            v = self.cache[key] = math.log(p)
        return v


# ------------------------------------------------------------------ V ads

CLEAR_EXPAND = {"att": "attends", "enc": "encore", "touj": "toujours", "av": "avec", "pr": "pour",
                "maint": "maintenant", "supp": "supplie", "suppl": "supplie", "pens": "pense", "nouv": "nouvelles",
                "ret": "retour", "abs": "absolument", "absol": "absolument", "conf": "confiance", "cour": "courage",
                "exist": "existence", "proch": "prochain", "heur": "heureux", "sec": "seconde", "ador": "adore",
                "compri": "compris", "etre": "etre", "reve": "reve", "meche": "meche", "verite": "verite",
                "gonflan": "gonflant", "plutot": "plutot", "suivr": "suivre", "cons": "conseil",
                "pend": "pendant", "env": "envoie", "etern": "eternellement", "tt": "tout", "jam": "jamais",
                "ad": "adresse", "aff": "affection", "lis": "lis", "sep": "separes"}
SHIFT6 = {"yhliony": ["en", "route"], "zyl": ["fer"], "zlcmyol": ["friseur"], "wbuox": ["chaud"],
          "xicanm": ["doigts"], "hycay": ["neige"], "muay": ["sage"], "mudy": ["sage"], "lyjim": ["repos"],
          "vihbyom": ["bonheur"], "lhoay": ["rouge"], "zuvly": ["fabre"], "pcyh": ["viens"], "licm": ["rois"]}
VARIANT = {"drija": "drijo", "drila": "drilo", "larja": "larjo", "fraxas": "fraxa", "flegos": "flego",
           "fleros": "flero", "flezo": "flezo", "flézo": "flezo", "ézi": "ezi", "mjpo": "mipo", "mijs": "mijo",
           "galkio": "galko", "alepo": "flepo", "tonj": "toni"}
CODE = re.compile(r"^(lar|dri|fra|fle|gal|des|mi|nu|ru|du|er|es|ga|to|ce|co|da|or|ar)[bcdfgjklmnprstvxz][aeiou]$"
                  r"|^(ca|di)[bcdfgjklmnprstvxz]ro$|^ezi$")


def v_ads():
    ads = []
    for line in open(os.path.join(HERE, "v_ads.txt"), encoding="utf-8"):
        ref, ct = line.rstrip("\n").split(" | ", 1)
        raw = [t for t in re.findall(r"[A-Za-zÀ-ÿ']+", ct)]
        toks, first = [], True
        for t in raw:
            w = fold(t).replace("'", "")
            if w in ("v",):
                continue
            if w == "anodrilo":
                toks += ["<num>", "@drilo"]
                first = False
                continue
            w = VARIANT.get(w, w)
            if re.fullmatch(r"a[bcdfgjklmnprstvxz]o", w):
                n = CONS.index(w[1]) + 1
                toks.append(WEEKDAY[n - 1] if first and n <= 7 else "<num>")
            elif re.fullmatch(r"ba[bcdfgjklmnprstvxz]o|be[bcdfgjklmnprstvxz]a|bi[bcdfgjklmnprstvxz]u"
                              r"|bo[bcdfgjklmnprstvxz]i|bign", w):
                toks.append("<num>")
            elif w in SHIFT6:
                toks += SHIFT6[w]
            elif CODE.match(w):
                toks.append("@" + w)
            elif w in CLEAR_EXPAND:
                toks.append(CLEAR_EXPAND[w])
            elif re.fullmatch(r"[a-z]+", w) and len(w) <= 2 or w in ("et", "de", "un", "une", "que", "mais", "moi",
                                                                   "tu", "tout", "tous", "ces", "ce", "dans", "sur",
                                                                   "pour", "en", "rien", "cher", "cheri", "merci",
                                                                   "seul", "bon", "apres", "midi", "avec", "depeche",
                                                                   "continue", "ange", "donc", "plaisir", "pourrais",
                                                                   "plein", "confiance", "meme", "aussi", "fait",
                                                                   "cruel", "avoir", "jaloux", "desires", "crois",
                                                                   "mieux", "avant", "prie", "gardant", "jusque"):
                toks.append(w)
            else:
                toks.append("<unk>")
            first = False
        ads.append((ref, toks))
    return ads


# ------------------------------------------------------------------ annealing

def candidates(lm, ads):
    clear_words = {t for _, toks in ads for t in toks if not t.startswith("@") and not t.startswith("<")}
    freq = lm.uni
    cands = [w for w, n in freq.items() if n >= 4 and w not in clear_words and not w.startswith("<")
             and w not in ("</s>", "unk") and len(w) >= 2]
    cands.sort(key=lambda w: -freq[w])
    return cands


def anneal(ads, lm, cands, restarts, steps, seed, log=print):
    """Simulated annealing over injective code-word -> word assignments; returns results best first."""
    codes = sorted({t for _, toks in ads for t in toks if t.startswith("@")})
    where = collections.defaultdict(set)
    for i, (_, toks) in enumerate(ads):
        for t in toks:
            if t.startswith("@"):
                where[t].add(i)

    def ad_score(toks, assign):
        s = ["<s>"] + [assign.get(t, t) for t in toks] + ["</s>"]
        total = 0.0
        for a, b in zip(s, s[1:]):
            if a == "<unk>" or b == "<unk>":
                continue
            total += lm.logp(a, b)
        return total

    results = []
    for r in range(restarts):
        rng = random.Random(seed * 1000 + r)
        pool = cands[:]
        rng.shuffle(pool)
        assign = {c: pool[i] for i, c in enumerate(codes)}
        used = set(assign.values())
        scores = [ad_score(toks, assign) for _, toks in ads]
        cur = sum(scores)
        best, best_assign = cur, dict(assign)
        t0, t1 = 3.0, 0.05
        for step in range(steps):
            T = t0 * (t1 / t0) ** (step / steps)
            c = rng.choice(codes)
            old = assign[c]
            if rng.random() < 0.3:
                c2 = rng.choice(codes)
                if c2 == c:
                    continue
                pairs = [(c, assign[c2]), (c2, old)]
            else:
                new = cands[int(rng.random() ** 2.5 * len(cands))]
                if new in used:
                    continue
                pairs = [(c, new)]
            touched = set()
            for cc, _ in pairs:
                touched |= where[cc]
            saved = {cc: assign[cc] for cc, _ in pairs}
            for cc, ww in pairs:
                assign[cc] = ww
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
                for cc, ww in saved.items():
                    assign[cc] = ww
        results.append({"restart": r, "score": best, "assign": best_assign})
        log(f"restart {r}: best log-prob {best:.1f}")
    results.sort(key=lambda x: -x["score"])
    return codes, results


def main():
    sents = corpus_sentences()
    lm = Bigram(sents)
    ads = v_ads()
    cands = candidates(lm, ads)
    codes, results = anneal(ads, lm, cands, RESTARTS, STEPS, SEED)
    print(f"corpus: {len(sents)} ads; V: {len(ads)} ads, {len(codes)} code words; {len(cands)} candidate meanings")
    json.dump({"codes": codes, "results": results, "ads": ads}, open(os.path.join(HERE, "lm_results.json"), "w",
              encoding="utf-8"), ensure_ascii=False, indent=0)
    print()
    print("code word (uses): meanings across restarts (best first)")
    uses = collections.Counter(t for _, toks in ads for t in toks if t.startswith("@"))
    for c in sorted(codes, key=lambda c: -uses[c])[:45]:
        ms = collections.Counter(res["assign"][c] for res in results)
        print(f"  {c[1:]:7} ({uses[c]:2}): " + ", ".join(f"{m}×{n}" for m, n in ms.most_common(4)))
    best = results[0]["assign"]
    print()
    print("best restart, first 12 ads:")
    for ref, toks in ads[:12]:
        print(f"  {ref}: " + " ".join(best.get(t, t).upper() if t.startswith("@") else t for t in toks))


if __name__ == "__main__":
    main()
