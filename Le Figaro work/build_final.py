"""Build final.json (input of render.py) from one or more workflow journals: solver families + both verifiers'
verdicts.

python -I build_final.py <journal.jsonl>[,<journal2.jsonl>...] [overrides.json]
- ad accepted  = both verifiers 'confirmed'            -> in final.json
- ad pending   = a verifier has not reported yet        -> in final.json with pending=True
- ad doubtful / refuted (any verifier)                   -> review.json only (never rendered)
- an ad found in several runs keeps its best state (accepted > pending > rejected); later run wins a tie
overrides.json (optional):
  {"families": {"cluster:family" or "family": {field: value, "family_name": new name,
                                               "merge_into": "othercluster:family"}},
   "ads": {ref: {field: value}}, "exclude": [ref, ...], "force_accept": [ref, ...]}
New families from different clusters stay separate unless merged with merge_into; a WARNING is printed
when two separate families get the same title. Writes final.json, review.json and status.txt."""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOLVED_DATE = "07/12/2026"

EXISTING = {  # family name -> (families-table label, ads-table cell, section title, folder)
    "one writer": ("One writer", "One writer", "One writer, 1881-1887", "1881-1887 one writer"),
    "b.": ("B.", "B.", "B. family", "1882-1886 B family"),
    "l. r. g.": ("L. R. G.", "L. R. G.", "L. R. G. family", "1879-1882 L. R. G. family"),
    "47 / 2 f.": ("47 / 2 F.", "47 / 2 F.", "47 and 2 F. family", "1879-1889 47 and 2 F. family"),
    "vta": ("VTA", "VTA", "VTA family", "1877-1879 VTA family"),
    "4747": ("4747", "4747", "4747 family", "1879 4747 family"),
    "c. h.": ("C. H.", "C. H.", "C. H. family", "1882-1886 C. H. family"),
    "berthe": ("Berthe", "Berthe", "Berthe family", "1881-1882 Berthe family"),
    "y7": ("Y7", "Y7", "Y7 family", "1889 Y7 family"),
    "chery": ("CHERY", "CHERY", "CHERY family", "1889 CHERY family"),
    "222": ("222", "222", "222 family", "1890-1893 222 family"),
    "v. e. 3": ("V. E. 3", "V. E. 3", "V. E. 3 family", "1889-1892 V. E. 3 family"),
    "mi": ("MI", "MI", "MI family", "1893 MI family"),
    "louis": ("Louis", "Louis", "Louis family", "1884 Louis family"),
    "lili": ("Lili", "Lili", "Lili family", "1889-1890 Lili family"),
    "25": ("25", "25", "25 family", "1894 25 family"),
    "2 (1898)": ("2 (1898)", "2 (1898)", "2 family, 1898", "1898 2 family"),
}
SIMPLE = {"simple keys", "simple key"}
RANK = {"accepted": 2, "pending": 1, "rejected": 0}


def safe(name):
    return re.sub(r'[\\/:*?"<>|]', "", name).strip()


def table_for(ref, table_md, n_read):
    """Key table of one simple-key ad: the whole table when the solver family has one ad, else the block whose
    bold header line (**ref ... **) names the ad."""
    if n_read == 1:
        return table_md
    blocks, cur = [], None
    for line in table_md.split("\n"):
        if line.startswith("**"):
            cur = [line, []]
            blocks.append(cur)
        elif cur is not None:
            cur[1].append(line)
    for head, body in blocks:
        if ref in head:
            return "\n".join(body).strip()
    return ""


def journal(path):
    labels, results = {}, {}
    for line in open(path, encoding="utf-8"):
        rec = json.loads(line)
        if rec.get("type") == "started":
            labels[rec["agentId"]] = rec.get("label", "")
        elif rec.get("type") == "result":
            results[rec["agentId"]] = rec.get("result")
    by_label = {labels.get(a, ""): r for a, r in results.items()}
    running = sorted(l for a, l in labels.items() if a not in results)
    return by_label, running


def main():
    paths = sys.argv[1].split(",")
    ov = json.load(open(sys.argv[2], encoding="utf-8")) if len(sys.argv) > 2 else {}
    ov_ads, ov_fams = ov.get("ads", {}), ov.get("families", {})
    exclude, force = set(ov.get("exclude", [])), set(ov.get("force_accept", []))
    cands, gaps, status, running_all = {}, [], [], []
    journals = [journal(p) for p in paths]
    # verdicts from any run, the newest run winning: a later run may re-check an earlier run's claim with the
    # same labels "verify-mech:<cluster>:<family>" / "verify-skeptic:<cluster>:<family>"
    latest = {}
    for by_label, _ in journals:
        latest.update({l: r for l, r in by_label.items() if l.startswith("verify-") and r})
    for run, (by_label, running) in enumerate(journals):
        running_all += running
        for label, sol in sorted(by_label.items()):
            if not label.startswith("solve:") or not sol:
                continue
            cluster = label[6:]
            gaps += [dict(g, cluster=cluster) for g in sol.get("cct_gaps", [])]
            status.append(f"[run {run + 1}] {cluster}: {len(sol.get('unsolved', []))} unsolved")
            for f in sol["families"]:
                lm, ls = f"verify-mech:{cluster}:{f['family_name']}", f"verify-skeptic:{cluster}:{f['family_name']}"
                mech = by_label.get(lm) or latest.get(lm)
                skep = by_label.get(ls) or latest.get(ls)
                n_read = sum(1 for x in f["ads"] if x["status"] != "unsolved")
                for a in f["ads"]:
                    if a["status"] == "unsolved" or a["ref"] in exclude:
                        continue
                    vm = next((x for x in (mech or {}).get("ads", []) if x["ref"] == a["ref"]), None)
                    vs = next((x for x in (skep or {}).get("ads", []) if x["ref"] == a["ref"]), None)
                    verdicts = [v["verdict"] for v in (vm, vs) if v]
                    if a["ref"] in force or (len(verdicts) == 2 and all(v == "confirmed" for v in verdicts)):
                        state = "accepted"
                    elif mech is None or skep is None:
                        state = "pending"
                    else:
                        state = "rejected"
                    status.append(f"  {a['ref']:22} {f['family_name']:14} {a['status']:8} {state:9} "
                                  f"mech={vm['verdict'] if vm else '-'} skep={vs['verdict'] if vs else '-'}")
                    c = {"run": run, "cluster": cluster, "fam": f, "ad": a, "state": state, "mech": vm, "skep": vs,
                         "n_read": n_read}
                    old = cands.get(a["ref"])
                    if old is None or RANK[state] >= RANK[old["state"]]:
                        cands[a["ref"]] = c
    fams_out, review = {}, []

    def fam_key(cluster, f):
        fov = ov_fams.get(f"{cluster}:{f['family_name']}", ov_fams.get(f["family_name"], {}))
        fname = fov.get("family_name", f["family_name"])
        low = fname.lower()
        kind = "simple" if low in SIMPLE else "existing" if low in EXISTING else "new"
        key = low if kind != "new" else fov.get("merge_into", f"{cluster}:{fname}").lower()
        return fov, fname, low, kind, key

    # family-level text comes from the family's own solver entry, never from a merged-in continuation
    src = {}
    for path_run, path in enumerate(paths):
        by_label, _ = journal(path)
        for label, sol in by_label.items():
            if label.startswith("solve:") and sol:
                for f in sol["families"]:
                    fov, _, _, _, key = fam_key(label[6:], f)
                    if "merge_into" not in fov:
                        src.setdefault(key, (f, fov))
    for ref, c in sorted(cands.items()):
        f, a, cluster, state = c["fam"], c["ad"], c["cluster"], c["state"]
        if state == "rejected":
            review.append({"cluster": cluster, "family": f["family_name"], "ad": a, "mech": c["mech"],
                           "skeptic": c["skep"]})
            continue
        if state == "pending" and os.environ.get("EXCLUDE_PENDING") == "1":
            status.append(f"  (left out, verification pending: {ref})")
            continue
        fov, fname, low, kind, key = fam_key(cluster, f)
        fam = fams_out.get(key)
        if fam is None:
            sf, sfov = src.get(key, (f, fov)) if "merge_into" in fov else (f, fov)
            base = sfov
            fam = {"name": fname, "kind": kind, "description": sf["description"],
                   "cipher_short": re.split(r"(?<=[a-z\)])\. ", sf["cipher_method"].strip())[0].rstrip("."),
                   "key_short": sf["key_summary"], "key_table_md": sf["key_table_md"], "ads": [], "_years": []}
            if kind == "simple":
                fam.update(title="Simple keys", joins="1880-1899 simple keys", row_label="Simple keys",
                           row_cell_name="Simple key", row_anchor_title="Simple keys")
            elif kind == "existing":
                lab, cell, sec, folder = EXISTING[low]
                fam.update(title=lab, joins=folder, row_label=lab, row_cell_name=cell, row_anchor_title=sec)
            fam.update({k: v for k, v in base.items() if k not in ("family_name", "merge_into")})
            fam.update({k: v for k, v in fov.items() if k not in ("family_name", "merge_into")})
            if kind == "new":
                fam["title"] = fov.get("title", base.get("title", f"{fname} family"))
            fams_out[key] = fam
        ad = {"ref": a["ref"],
              "cipher_method": a["cipher_method"] or f["cipher_method"],
              "key_summary": a["key_summary"] or f["key_summary"],
              "key_table_md": table_for(a["ref"], f["key_table_md"], c["n_read"]) if kind == "simple" else "",
              "raw": a["raw_decryption"], "plaintext": a["plaintext"], "language": f["language"],
              "translation": a["translation_en"], "notes": a["notes"],
              "uncertain": bool(a["uncertain"] or a["status"] == "partial"),
              "pending": state == "pending"}
        ad.update(ov_ads.get(a["ref"], {}))
        fam["ads"].append(ad)
        fam["_years"].append(int(a["ref"][:4]))
    titles = {}
    for key, fam in fams_out.items():
        ys = sorted(set(fam.pop("_years")))
        years = str(ys[0]) if len(ys) == 1 else f"{ys[0]}-{ys[-1]}"
        fam.setdefault("years", years)
        if fam["kind"] == "new":
            fam.setdefault("folder", f"{fam['years']} {safe(fam['name'])} family")
        elif fam["kind"] == "simple":
            fam.setdefault("folder", f"{fam['years']} simple keys")
        else:
            fam.setdefault("folder", fam["joins"])
        titles.setdefault(fam["title"].lower(), []).append(key)
    for t, keys in titles.items():
        if len(keys) > 1:
            status.append(f"WARNING: families {keys} share the title '{t}': rename one or merge with merge_into")
    final = {"solved_date": SOLVED_DATE, "families": list(fams_out.values())}
    json.dump(final, open(os.path.join(HERE, "final.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump({"review": review, "cct_gaps": gaps}, open(os.path.join(HERE, "review.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    n_acc = sum(1 for f in fams_out.values() for a in f["ads"] if not a["pending"])
    n_pend = sum(1 for f in fams_out.values() for a in f["ads"] if a["pending"])
    status.append(f"accepted {n_acc}, pending {n_pend}, rejected {len(review)}, families {len(fams_out)}; "
                  f"running agents: {', '.join(running_all)}")
    open(os.path.join(HERE, "status.txt"), "w", encoding="utf-8").write("\n".join(status) + "\n")
    print("\n".join(status))


main()
