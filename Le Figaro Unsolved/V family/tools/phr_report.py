"""Summarise the phrase-level runs that exist so far (re-run when more finish).
python -I phr_report.py  -> prints: controls, V-alone and P-alone stability across seeds, sharing test."""
import collections
import glob
import json
import os
import re
import statistics
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)


def load(pattern):
    out = []
    for f in sorted(glob.glob(pattern)):
        try:
            out.append((f, json.load(open(f, encoding="utf-8"))))
        except Exception as e:  # noqa: BLE001
            print("  skip", f, e)
    return out


print("== controls (phrase-coded, Jean held out)")
for f, c in load("phr_control_*.json"):
    accs = c["accs"]
    cal = c["calib"]
    top = cal.get("12", [0, 0])
    mid = [sum(v[i] for k, v in cal.items() if 8 <= int(k) <= 11) for i in (0, 1)]
    print(f"  {os.path.basename(f):40} lam={c['lam']}: acc best {accs[0]:.1%} mean {statistics.mean(accs):.1%}; "
          f"phrases right {c['phrase_types'][0]}/{c['phrase_types'][1]}; 12+: {top[0]}/{top[1]}; 8-11: {mid[0]}/{mid[1]}")


def stability(files, label, top=25):
    runs = [json.load(open(f, encoding="utf-8")) for f in files]
    if not runs:
        print(f"== {label}: no runs"); return
    keys = runs[0]["keys"]
    uses = runs[0]["uses"]
    n_total = sum(len(r["results"]) for r in runs)
    print(f"== {label}: {len(runs)} runs, {n_total} restarts; per run (file, restarts, best score): "
          + ", ".join(f"{os.path.basename(f)} {len(r['results'])} {r['results'][0]['score']:.0f}" for f, r in zip(files, runs)))
    rows = []
    for k in keys:
        cnt = collections.Counter(res["assign"][k] for r in runs for res in r["results"])
        m, n = cnt.most_common(1)[0]
        per_run = [collections.Counter(res["assign"][k] for res in r["results"]).get(m, 0) for r in runs]
        rows.append((k, uses.get(k, 0), m, n, per_run, cnt.most_common(3)[1:]))
    rows.sort(key=lambda r: -r[3] / n_total)
    print(f"  key            uses  modal meaning (count/{n_total}; per run)  next")
    for k, u, m, n, pr, nxt in rows[:top]:
        print(f"  {k:14} {u:4}  {m:22} {n:3} {pr}  " + ", ".join(f"{w} {c}" for w, c in nxt))


stability(sorted(glob.glob("phr_v_identity_lam1.0_s*.json")) + sorted(glob.glob("phr_c_v_lam1_s*.json")), "V alone, lam 1")
stability(sorted(glob.glob("phr_v_identity_lam0.0_s*.json")), "V alone, lam 0", top=12)
stability(sorted(glob.glob("phr_p_identity_lam1.0_s*.json")) + sorted(glob.glob("phr_c_p_lam1_s*.json")), "P alone, lam 1", top=30)

print("== sharing test (P+V, lam 1): total score, best of the restarts")
ident = load("phr_pv_identity_lam1.0_s1.json") + load("phr_c_pv_identity_lam1.json") + load("phr_c_pv_identity_lam1_s2.json")
for f, r in ident:
    sc = [x["score"] for x in r["results"]]
    print(f"  no sharing {os.path.basename(f)}: best {max(sc):.1f}, median {statistics.median(sc):.1f}, "
          f"spread best-median {max(sc) - statistics.median(sc):.1f}, {len(sc)} restarts")
rand = load("phr_pv_random*.json") + load("phr_c_pv_random*.json")
if rand:
    best = [max(x["score"] for x in r["results"]) for _, r in rand]
    nres = sorted({len(r["results"]) for _, r in rand})
    nmaps = len({json.dumps(r["map"], sort_keys=True) for _, r in rand})
    print(f"  random mappings: n={len(best)} runs ({nmaps} distinct mappings), restarts per run {nres}; best-of-run scores: "
          f"max {max(best):.1f}, median {statistics.median(best):.1f}, min {min(best):.1f}")
    top3 = sorted(zip(best, [os.path.basename(f) for f, _ in rand]), reverse=True)[:3]
    for b, f in top3:
        r = next(r for ff, r in rand if ff.endswith(f))
        print(f"    {f}: {b:.1f} mapping {r['map']}")
for f, r in load("phr_c_pv_rand*_48.json"):
    sc = [x["score"] for x in r["results"]]
    print(f"  random mapping re-run {os.path.basename(f)}: best {max(sc):.1f}, median {statistics.median(sc):.1f}, {len(sc)} restarts")
search = load("phr_pv_search_c_lam1.json")
for f, r in search:
    sc = [x["score"] for x in r["results"]]
    print(f"  search best mapping {r['map']}: final best {max(sc):.1f} ({len(sc)} restarts)")
    tr = r.get("search_trace") or []
    if tr:
        print(f"    trace: identity {tr[0]['score']:.1f} -> best {max(t['score'] for t in tr):.1f} over {len(tr)} evaluations")
