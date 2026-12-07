"""Adversarial check of the claimed 'Gand' family key (letters = position + 6 on the 25-letter alphabet).
1) Decode the 3 ads mechanically and count segmentations.
2) Try every rival rule: offsets 0..25, alphabets 26 / 25-no-W / 25-no-J / 25-no-K, forward/backward,
   best segmentation per word (by word hits then n-gram), and rank.
3) Scan the whole corpus for other ads that parse under the claimed key and contain dictionary words.
"""
import sys, re, datetime, itertools
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

ADS = {
    "18781214": "71818 1930 141172426 71818 1930 18212811",
    "18781227": "1372010 2811201024. 191518. 87.. 72410",
    "18790115": "1372010 1611271015 222421878189 19 15 18 87",
}
ALPHABETS = {
    "26": "ABCDEFGHIJKLMNOPQRSTUVWXYZ",
    "25noW": "ABCDEFGHIJKLMNOPQRSTUVXYZ",
    "25noJ": "ABCDEFGHIKLMNOPQRSTUVWXYZ",
    "25noK": "ABCDEFGHIJLMNOPQRSTUVWXYZ",
}


def segs(w, table):
    out = []
    def rec(i, acc):
        if i == len(w):
            out.append(list(acc)); return
        for L in (1, 2):
            p = w[i:i + L]
            if len(p) == L and p[0] != "0" and int(p) in table:
                acc.append(int(p)); rec(i + L, acc); acc.pop()
    rec(0, [])
    return out


def words_of(ct):
    return [w for w in re.split(r"[\s.]+", ct) if w]


def decode_best(ct, table):
    """Return (n_words_parsed, n_total_words, best text, n_segmentation_choices)."""
    res = []
    nchoice = 1
    parsed = 0
    for w in words_of(ct):
        ss = segs(w, table)
        if not ss:
            res.append("?" * len(w)); continue
        parsed += 1
        nchoice *= len(ss)
        cands = ["".join(table[n] for n in s) for s in ss]
        cands.sort(key=lambda c: (F.is_word(c), len(c) >= 2 and F.score(c + c, "french")), reverse=True)
        res.append(cands[0])
    return parsed, len(words_of(ct)), " ".join(res), nchoice


print("=== 1) claimed key, 25 letters no W, A=7 ===")
claimed = {i + 7: ch for i, ch in enumerate(ALPHABETS["25noW"])}
for ref, ct in ADS.items():
    out = []
    for w in words_of(ct):
        ss = segs(w, claimed)
        out.append(f"{w}->{['-'.join(map(str, s)) for s in ss]}")
    print(ref, *out, sep="\n   ")
    p, n, txt, nc = decode_best(ct, claimed)
    print("  =>", txt, "| segmentations:", nc)

print("\n=== 2) rival rules (all three ads jointly) ===")
rows = []
for aname, alph in ALPHABETS.items():
    for direction in ("fwd", "bwd"):
        for k in range(0, 26):
            a = alph if direction == "fwd" else alph[::-1]
            table = {i + 1 + k: ch for i, ch in enumerate(a)}
            parsed = total = 0
            texts = []
            hits = 0; nwords = 0; ncho = 1
            for ref, ct in ADS.items():
                p, n, txt, nc = decode_best(ct, table)
                parsed += p; total += n; texts.append(txt); ncho *= nc
                for t in txt.split():
                    if "?" not in t:
                        nwords += 1
                        hits += F.is_word(t)
            alltxt = "".join(texts).replace(" ", "").replace("?", "")
            sc = F.score(alltxt, "french") if parsed == total else 0
            sce = F.score(alltxt, "english") if parsed == total else 0
            rows.append((parsed == total, hits, max(sc, sce), aname, direction, k, ncho, " | ".join(texts)))
rows.sort(key=lambda r: (r[0], r[1], r[2]), reverse=True)
for r in rows[:15]:
    print(f"allparse={r[0]} wordhits={r[1]:2d} ngram={r[2]:6.1f} {r[3]:6s} {r[4]} A={1 + r[5]:2d} segchoices={r[6]}  {r[7]}")
print("rules where all words parse:", sum(1 for r in rows if r[0]), "of", len(rows))

print("\n=== 3) day of week ===")
for d in ("1878-12-14", "1878-12-27", "1879-01-15", "1879-03-09"):
    dt = datetime.date.fromisoformat(d)
    print(d, dt.strftime("%A"))

print("\n=== 4) other corpus ads that parse fully under the claimed key ===")
for ad in F.corpus():
    ct = ad["ct"]
    toks = [w for w in re.split(r"[\s.,;:\-—]+", ct) if w]
    dig = [w for w in toks if w.isdigit() and len(w) >= 3]
    if len(dig) < 2:
        continue
    good = []
    for w in dig:
        ss = segs(w, claimed)
        if len(ss) >= 1:
            good.append("".join(claimed[n] for n in ss[0]))
    if len(good) >= max(2, int(0.7 * len(dig))):
        hits = sum(F.is_word(g) for g in good if len(g) >= 3)
        if hits >= 1:
            print(ad["ref"], "|", ct[:90], "|", " ".join(good)[:90], "| hits", hits)
