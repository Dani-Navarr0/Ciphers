"""Control for lm_decode.py: can word-level LM decoding recover a codebook at the V family's size?

Takes 56 decrypted ads of one couple (default: Jean, 1896), removes ALL of that couple's ads from the training
corpus, replaces the K most frequent non-function words with code labels so that about 66% of tokens are coded
(V: 561 of 845 tokens, 102 code types), runs the same annealer and measures:
- token accuracy (share of coded tokens decoded to the true word),
- for each code type, the modal meaning across restarts and its count, and how often the modal meaning is right
  as a function of that count (calibration of the 'stable across restarts' signal).

python -I lm_benchmark.py [couple_regex] [year_prefix] [restarts] [steps] [seed]"""
import collections
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv_saved = list(sys.argv)
import lm_decode as L  # noqa: E402

args = sys.argv_saved
COUPLE = args[1] if len(args) > 1 else "Jean"
YEAR = args[2] if len(args) > 2 else "1896"
RESTARTS = int(args[3]) if len(args) > 3 else 24
STEPS = int(args[4]) if len(args) > 4 else 300000
SEED = int(args[5]) if len(args) > 5 else 3
CLEAR = {"et", "de", "que", "mais", "avec", "pour", "tout", "toujours", "encore", "moi", "tu", "cher", "cheri",
         "merci", "seul", "un", "une", "en", "dans", "sur", "rien", "ce", "ces", "tous", "donc", "aussi", "meme",
         "attends", "pense", "adore", "nouvelles", "retour", "viens", "confiance", "courage", "maintenant", "avant",
         "mieux", "prie", "supplie", "a", "au", "je", "le", "la", "les", "des", "du", "ou"}

rows = json.load(open(os.path.join(L.HERE, "decrypted.json"), encoding="utf-8"))
held = [r for r in rows if re.search(COUPLE, r["ref"]) and r["ref"].startswith(YEAR)][:56]
train_rows = [r for r in rows if not re.search(COUPLE, r["ref"])]


def toks_of(text):
    t = re.sub(r"\?[^?]*\?", " <unk> ", text).replace("[", "").replace("]", "")
    t = re.sub(r"\(\?\)", "", t)
    t = re.sub(r"^\s*[^-]{0,25}\s-\s", "", t)
    return ["<num>" if x.isdigit() else L.fold(x) for x in re.findall(r"[a-zA-ZÀ-ÿ]+|\d+", t)]


train = [s for s in (toks_of(r["text"]) for r in train_rows) if len(s) >= 2]
lm = L.Bigram(train)
plain = [(r["ref"], toks_of(r["text"])) for r in held]
freq = collections.Counter(w for _, t in plain for w in t if w not in CLEAR and w != "<unk>" and len(w) >= 2
                           and w != "<num>")
total = sum(len(t) for _, t in plain)
coded_types, coded_tokens = [], 0
for w, n in freq.most_common():
    if coded_tokens / total >= 0.66 or len(coded_types) >= 102:
        break
    coded_types.append(w)
    coded_tokens += n
label = {w: f"@c{i:03d}" for i, w in enumerate(coded_types)}
truth = {v: k for k, v in label.items()}
ads = [(ref, [label.get(w, w) for w in t]) for ref, t in plain]
print(f"held-out: {len(ads)} ads of {COUPLE} {YEAR}, {total} tokens; coded {coded_tokens} tokens "
      f"({coded_tokens / total:.0%}) in {len(coded_types)} types; training: {len(train)} ads")
cands = L.candidates(lm, ads)
missing = [w for w in coded_types if w not in cands]
print(f"{len(cands)} candidate meanings; true meanings missing from the candidates: {len(missing)} {missing[:15]}")
codes, results = L.anneal(ads, lm, cands, RESTARTS, STEPS, SEED, log=lambda s: None)
uses = collections.Counter(t for _, toks in ads for t in toks if t.startswith("@"))
best = results[0]["assign"]
acc_best = sum(uses[c] for c in codes if best[c] == truth[c]) / sum(uses.values())
accs = [sum(uses[c] for c in codes if res["assign"][c] == truth[c]) / sum(uses.values()) for res in results]
print(f"token accuracy: best-scoring restart {acc_best:.1%}; mean over restarts {sum(accs) / len(accs):.1%}; "
      f"max {max(accs):.1%}")
calib = collections.defaultdict(lambda: [0, 0])
rows_out = []
for c in sorted(codes, key=lambda c: -uses[c]):
    ms = collections.Counter(res["assign"][c] for res in results)
    m, n = ms.most_common(1)[0]
    ok = m == truth[c]
    calib[min(n, 12)][0] += ok
    calib[min(n, 12)][1] += 1
    rows_out.append((c, truth[c], uses[c], m, n, ok))
print("modal meaning count across restarts -> share correct (types):")
for n in sorted(calib):
    k, t = calib[n]
    print(f"  {n:2}{'+' if n == 12 else ' '}/{RESTARTS}: {k}/{t}")
print("most frequent code types: truth | uses | modal meaning x count")
for c, tr, u, m, n, ok in rows_out[:30]:
    print(f"  {tr:12} {u:3} | {m:12} x{n:2} {'OK' if ok else ''}")
json.dump({"couple": COUPLE, "year": YEAR, "acc_best": acc_best, "accs": accs, "rows": rows_out,
           "calibration": {str(k): v for k, v in calib.items()}},
          open(os.path.join(L.HERE, f"lm_benchmark_{COUPLE}_{YEAR}.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=0)
