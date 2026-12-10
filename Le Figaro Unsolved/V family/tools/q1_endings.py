"""Q1: ending vowels of V code words.
- per-page / per-entry ending tables (printed and emended modes)
- test candidate rules that predict the ending from the page syllable (date-vowel permutation, constant,
  u->a, cyclic over the syllable index with period p), with a shuffle baseline for the cyclic fits
- the -a / -o variants in context.
Run: python -I q1_endings.py
"""
import collections
import itertools
import random
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vparse import CONS, load, label

sys.stdout.reconfigure(encoding="utf-8")

# page syllable = stem with the inserted letter removed (hypothesis to be tested in q2)
CORE = {"lar": "la", "dri": "di", "fra": "fa", "fle": "fe", "gal": "ga", "des": "de", "er": "e", "es": "e",
        "ar": "a", "or": "o", "ca·r": "ca", "di·r": "di", "ga": "ga", "mi": "mi", "nu": "nu", "ru": "ru",
        "du": "du", "to": "to", "ce": "ce", "co": "co", "da": "da", "e": "e", "a": "a",
        "ba": "ba", "be": "be", "bi": "bi", "bo": "bo"}
SYLC = " bcdfgjklmnprstvxz"   # '' (vowel-initial) = 0, then the 17 slot consonants
VOW = "aeiou"


def sylidx(s):
    c = "" if s[0] in VOW else s[0]
    return (SYLC.index(c) if c else 0) * 5 + VOW.index(s[-1])


def main():
    for mode in ("printed", "emended"):
        ads = load(mode)
        toks = [t for _, ts in ads for t in ts if t["kind"] in ("CODE", "NUM", "WDAY", "DATE") and t["stem"]]
        print(f"=== mode {mode}: {len(toks)} code/number/date tokens")
        per_stem = collections.defaultdict(collections.Counter)
        per_entry = collections.defaultdict(collections.Counter)
        for t in toks:
            per_stem[t["stem"]][t["end"]] += 1
            per_entry[(t["stem"], t["slot"])][t["end"]] += 1
        print("stem   core  tokens  endings")
        for s, c in sorted(per_stem.items(), key=lambda x: -sum(x[1].values())):
            print(f"  {s:6} {CORE.get(s, s):4} {sum(c.values()):5}  {dict(c)}")
        mixed = {k: v for k, v in per_entry.items() if len(v) > 1}
        print("entries (stem, slot) printed with more than one ending:", {f"{k[0]}{CONS[k[1]-1] if k[1] else '?'}": dict(v) for k, v in mixed.items()})
        # purity
        ent_major = sum(max(v.values()) for v in per_entry.values())
        page = collections.defaultdict(collections.Counter)
        for t in toks:
            page[CORE.get(t["stem"], t["stem"])][t["end"]] += 1
        page_major = sum(max(v.values()) for v in page.values())
        stem_major = sum(max(v.values()) for v in per_stem.values())
        n = len(toks)
        print(f"token purity: entry-level {ent_major}/{n} = {ent_major/n:.3f}; stem-level {stem_major}/{n} = {stem_major/n:.3f}; "
              f"core-page level {page_major}/{n} = {page_major/n:.3f}")
        # stems whose tokens are not all one ending
        for s, c in per_stem.items():
            if len(c) > 1:
                print(f"   mixed stem {s}: {dict(c)}")
        print()

    # ---- rule tests on page (type) level, emended mode ----
    ads = load("emended")
    toks = [t for _, ts in ads for t in ts if t["kind"] in ("CODE", "NUM", "WDAY", "DATE") and t["stem"]]
    page = collections.defaultdict(collections.Counter)
    for t in toks:
        page[CORE.get(t["stem"], t["stem"])][t["end"]] += 1
    maj = {p: c.most_common(1)[0][0] for p, c in page.items()}
    print("page majority endings (emended):", {p: f"{maj[p]} {dict(page[p])}" for p in sorted(page, key=sylidx)})
    print()
    DATEPERM = {"a": "o", "e": "a", "i": "u", "o": "i", "u": "e"}
    rules = {
        "date-vowel permutation a>o e>a i>u o>i (u>e)": lambda p: DATEPERM[p[-1]],
        "always o": lambda p: "o",
        "a if page vowel u, else o": lambda p: "a" if p[-1] == "u" else "o",
    }
    numpages = {"a", "ba", "be", "bi", "bo"}
    for name, f in rules.items():
        ok_t = sum(page[p][e] for p in page for e in page[p] if f(p) == e)
        ntot = sum(sum(c.values()) for c in page.values())
        ok_p = [p for p in page if f(p) == maj[p]]
        bad_p = [p for p in page if f(p) != maj[p]]
        cont = [p for p in page if p not in numpages]
        print(f"rule '{name}': tokens {ok_t}/{ntot}; pages right {len(ok_p)}/{len(page)}; "
              f"content pages right {len([p for p in cont if f(p) == maj[p]])}/{len(cont)}; wrong: {sorted(bad_p, key=sylidx)}")
    print()
    # cyclic rule: ending = g(sylidx mod p), g fitted freely (best assignment); compare with shuffled endings
    pages = sorted(page, key=sylidx)
    idx = {p: sylidx(p) for p in pages}
    obs = [maj[p] for p in pages]

    def best_fit(endings, per):
        groups = collections.defaultdict(collections.Counter)
        for p, e in zip(pages, endings):
            groups[idx[p] % per][e] += 1
        return sum(max(c.values()) for c in groups.values())

    rng = random.Random(1)
    print(f"cyclic rule over syllable index (a=0, ba=5, be=6, ... index = consonant*5 + vowel), {len(pages)} pages:")
    print("  period  fit(observed)  mean fit(shuffled endings, 2000x)  p(shuffled >= observed)")
    for per in range(2, 13):
        f_obs = best_fit(obs, per)
        sims = []
        for _ in range(2000):
            sh = obs[:]
            rng.shuffle(sh)
            sims.append(best_fit(sh, per))
        pv = sum(s >= f_obs for s in sims) / len(sims)
        print(f"  {per:6} {f_obs:6}/{len(pages)}        {sum(sims)/len(sims):6.2f}                     {pv:.3f}")
    print()
    # the 4-vowel date-page variant: index over (a, ba, be, bi, bo, bu, ca ...) as in the question
    print("number-page syllable sequence with endings: ", [(p, idx[p], maj[p]) for p in pages if p in numpages or p in ("ce", "co")])

    # ---- variants in context ----
    print("\n-a / -o variants in context (emended):")
    ctx = collections.defaultdict(list)
    for ref, ts in ads:
        for i, t in enumerate(ts):
            if t["kind"] == "CODE" or t["kind"] in ("WDAY", "NUM"):
                L = label(ts[i - 1]) if i > 0 else "^"
                R = label(ts[i + 1]) if i + 1 < len(ts) else "$"
                ctx[t["word"]].append((ref[2:8], L, R))
    for a, o in [("drija", "drijo"), ("drila", "drilo"), ("larja", "larjo"), ("afa", "afo"), ("galda", "galbo"),
                 ("gata", None), ("gala", None), ("galko", None), ("fraxas", "fraxa"), ("flegos", "flego"), ("fleros", "flero")]:
        print(f"  {a}: {ctx.get(a)}")
        if o:
            print(f"     {o}: {ctx.get(o)}")


if __name__ == "__main__":
    main()
