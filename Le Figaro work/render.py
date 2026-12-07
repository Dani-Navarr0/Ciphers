"""Write the newly solved Le Figaro ads into the Ciphers repo, following the 'to be reported' pattern of
commits d6cd2ce/b83c8c9 (6-7 Dec 2026). Idempotent: final.json is the single source of truth, every page is
rebuilt from the base commit, so it can be re-run after each update.

python -I render.py final.json
  1. moves (git mv) every ad in final.json (+ image) from 'Le Figaro Unsolved' or from another
     'to be reported' folder into Solved/Le Figaro/to be reported/<folder>/; moves back to
     'Le Figaro Unsolved' any ad in 'to be reported' that is no longer in final.json;
  2. rebuilds the ad reports (from the base version of each ad file), family READMEs, the to-be-reported
     README and solutions_list.txt, the flagged rows in Solved/Le Figaro/README.md and the unsolved README.
final.json: see load_final()."""
import json
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.environ.get("CIPHERS_REPO", os.path.dirname(HERE))   # this folder is <repo>/Le Figaro work
BASE = "a1b0427"          # repo state before this round (68 ads reported, 'to be reported' empty)
U_REL = "Le Figaro Unsolved"
S_REL = "Solved/Le Figaro"
T_REL = "Solved/Le Figaro/to be reported"
FLAG = "🚩"


def P(rel):
    return os.path.join(REPO, *rel.split("/"))


def load_final(path):
    """final.json = {"solved_date": "07/12/2026", "families": [family]}; family =
    {name, title, folder, years, kind: new|simple|existing, joins (existing folder, for simple/existing),
     row_label / row_cell_name / row_anchor_title (for simple/existing), description, cipher_short, key_short,
     key_table_md, pending (bool: verification not finished), ads: [{ref, cipher_method, key_summary,
     key_table_md, raw, plaintext, language, translation, notes: [..], uncertain, pending}]}"""
    final = json.load(open(path, encoding="utf-8"))
    corpus = {r["ref"]: r for r in json.load(open(os.path.join(HERE, "corpus.json"), encoding="utf-8"))}
    for fam in final["families"]:
        for ad in fam["ads"]:
            ad["date"] = corpus[ad["ref"]]["date"]
            ad["file"] = corpus[ad["ref"]]["file"]
            ad["ymd"] = corpus[ad["ref"]]["ymd"]
        fam["ads"].sort(key=lambda a: (a["ymd"], a["ref"]))
    final["families"] = [f for f in final["families"] if f["ads"]]
    return final


def anchor(title):
    t = re.sub(r"[^\w\s-]", "", title.lower())
    return re.sub(r"\s", "-", t.strip())


def key_cell(ad):
    cell = ad["key_summary"] + (" (reading partly uncertain)" if ad["uncertain"] else "")
    return cell + (" — verification pending" if ad.get("pending") else "")


def base_text(rel):
    out = subprocess.run(["git", "-C", REPO, "show", f"{BASE}:{rel}"], capture_output=True, check=True)
    return out.stdout.decode("utf-8").replace("\r\n", "\n")


def write(rel, text):
    path = P(rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def git(*args):
    """git in the Ciphers repo; retries while another git process holds index.lock."""
    import time
    for attempt in range(30):
        r = subprocess.run(["git", "-C", REPO, *args], capture_output=True, text=True)
        if r.returncode == 0:
            return
        if "index.lock" not in r.stderr:
            break
        time.sleep(2)
    raise SystemExit(f"git {' '.join(args)} failed: {r.stderr.strip()}")


# ------------------------------------------------------------------ moves

def tbr_ads():
    """{ref: (folder, md file name)} of every ad file currently in 'to be reported'."""
    found = {}
    root = P(T_REL)
    for folder in os.listdir(root):
        d = os.path.join(root, folder)
        if not os.path.isdir(d):
            continue
        for name in os.listdir(d):
            m = re.match(r".+ - (.+)\.md$", name)
            if m and name != "README.md":
                found[m.group(1)] = (folder, name)
    return found


def move_all(final):
    wanted = {ad["ref"]: (fam["folder"], ad["file"]) for fam in final["families"] for ad in fam["ads"]}
    have = tbr_ads()
    # back to unsolved: ads no longer in final.json (restore the base file content too)
    for ref, (folder, name) in have.items():
        if ref not in wanted:
            git("mv", P(f"{T_REL}/{folder}/{name}"), P(f"{U_REL}/{name}"))
            git("mv", P(f"{T_REL}/{folder}/images/{ref}.jpg"), P(f"{U_REL}/images/{ref}.jpg"))
            write(f"{U_REL}/{name}", base_text(f"{U_REL}/{name}"))
    for ref, (folder, name) in wanted.items():
        dest_md, dest_img = f"{T_REL}/{folder}/{name}", f"{T_REL}/{folder}/images/{ref}.jpg"
        os.makedirs(os.path.dirname(P(dest_img)), exist_ok=True)
        if ref in have and have[ref][0] != folder:
            old = have[ref][0]
            git("mv", P(f"{T_REL}/{old}/{name}"), P(dest_md))
            git("mv", P(f"{T_REL}/{old}/images/{ref}.jpg"), P(dest_img))
        elif ref not in have:
            git("mv", P(f"{U_REL}/{name}"), P(dest_md))
            git("mv", P(f"{U_REL}/images/{ref}.jpg"), P(dest_img))
    # remove family folders left without ads
    root = P(T_REL)
    folders = {fam["folder"] for fam in final["families"]}
    for folder in os.listdir(root):
        d = os.path.join(root, folder)
        if os.path.isdir(d) and folder not in folders:
            subprocess.run(["git", "-C", REPO, "rm", "-q", "-r", "--cached", "--ignore-unmatch", d], check=True)
            shutil.rmtree(d)


# ------------------------------------------------------------------ pages

def quote(text):
    return "\n".join("> " + line if line.strip() else ">" for line in text.strip().split("\n"))


def banner(final, ad):
    b = (f"> **{FLAG} To be reported** — solved {final['solved_date']}, not yet reported to "
         f"apprendre-en-ligne.net.")
    if ad.get("pending"):
        b += " **Verification pending:** independent checks of this reading are still running."
    return b


def ad_report(final, fam, ad):
    text = base_text(f"{U_REL}/{ad['file']}").rstrip("\n")
    title, rest = text.split("\n", 1)
    text = f"{title}\n\n{banner(final, ad)}\n{rest}"
    lang = ad.get("language") or "French"
    table = ad.get("key_table_md") or fam.get("key_table_md") or ""
    parts = [text, "", "---", "", "## Solution", "",
             f"**Cipher method:** {ad['cipher_method'].strip()}", "",
             f"**Key:** {ad['key_summary'].strip()}", ""]
    if table.strip():
        parts += [table.strip(), ""]
    parts += ["**Raw decryption**", "", quote(ad["raw"]), "",
              f"**Plaintext ({lang})**", "", quote(ad["plaintext"]), "",
              "**English translation**", "", quote(ad["translation"]), ""]
    if ad["notes"]:
        parts += ["**Notes**", ""] + [f"- {n.strip()}" for n in ad["notes"]] + [""]
    parts += [f"Solved by Daniel Navarro (dnl) - {final['solved_date']}", ""]
    write(f"{T_REL}/{fam['folder']}/{ad['file']}", "\n".join(parts))


def family_readme(fam):
    n = len(fam["ads"])
    out = f"# Le Figaro — {fam['title']}, to be reported\n\n"
    out += (f"{n} solved ad{'s' if n > 1 else ''}, not reported to apprendre-en-ligne.net yet. Part of "
            f"[to be reported](<../README.md>); the families and keys of all solved ads are in "
            f"[Solved/Le Figaro](<../../README.md>).\n\n")
    body = f"{FLAG} Not reported yet. {fam['description'].strip()}"
    if fam["kind"] in ("simple", "existing"):
        body += f" Once reported, they join [{fam['joins']}](<../../{fam['joins']}/README.md>)."
    if any(a.get("pending") for a in fam["ads"]):
        body += " **Verification pending** for the ads marked so below: independent checks are still running."
    out += body + "\n\n"
    if fam.get("key_table_md", "").strip() and fam["kind"] != "simple":
        out += fam["key_table_md"].strip() + "\n\n"
    out += "| # | Date | Reference | Key | File |\n|---|---|---|---|---|\n"
    for i, ad in enumerate(fam["ads"], 1):
        out += f"| {i} | {ad['date']} | {ad['ref']} | {key_cell(ad)} | [{ad['file']}](<{ad['file']}>) |\n"
    write(f"{T_REL}/{fam['folder']}/README.md", out)


def solutions_line(ad):
    line = f'{ad["ref"]} - "{ad["plaintext"].strip()}" - ' + ad["key_summary"]
    return line + (" (reading partly uncertain)" if ad["uncertain"] else "")


def all_ads(final):
    rows = [(ad, fam) for fam in final["families"] for ad in fam["ads"]]
    rows.sort(key=lambda r: (r[0]["ymd"], r[0]["ref"]))
    return rows


def fam_anchor_title(fam):
    return fam["title"] if fam["kind"] == "new" else fam["row_anchor_title"]


def tbr_readme(final):
    rows = all_ads(final)
    out = "# Le Figaro — Solved, to be reported\n\n"
    out += (f"{len(rows)} solved ads that have not been reported to [apprendre-en-ligne.net]"
            f"(https://apprendre-en-ligne.net/crypto/Figaro/annonces.php) yet, one folder per cipher family. "
            f"Once reported, move each family folder to [Solved/Le Figaro](<../README.md>)")
    joins = [f for f in final["families"] if f["kind"] != "new"]
    if joins:
        out += " (" + "; ".join(f"the {f['name']} ads join its *{f['joins']}* folder" for f in joins) + ")"
    out += ".\n\n"
    pending = [ad for ad, _ in rows if ad.get("pending")]
    if pending:
        out += (f"**Verification pending** for {len(pending)} of them (marked in the tables): independent checks "
                f"of these readings are still running; do not report them yet.\n\n")
    out += "One-line summaries of all of them (`reference - \"plaintext\" - key`) are in [solutions_list.txt](solutions_list.txt).\n\n"
    out += "| Family | Ads | Folder |\n|---|---|---|\n"
    for fam in final["families"]:
        out += (f"| [{fam['name']}](<../README.md#{anchor(fam_anchor_title(fam))}>) | {len(fam['ads'])} | "
                f"[{fam['folder']}](<{fam['folder']}/README.md>) |\n")
    out += "\n| # | Date | Reference | Family | File |\n|---|---|---|---|---|\n"
    for i, (ad, fam) in enumerate(rows, 1):
        name = fam["name"] + (" (verification pending)" if ad.get("pending") else "")
        out += (f"| {i} | {ad['date']} | {ad['ref']} | [{name}](<../README.md#{anchor(fam_anchor_title(fam))}>) | "
                f"[{ad['file']}](<{fam['folder']}/{ad['file']}>) |\n")
    write(f"{T_REL}/README.md", out)
    write(f"{T_REL}/solutions_list.txt", "".join(solutions_line(ad) + "\n" for ad, _ in rows if not ad.get("pending")))
    if os.path.exists(P(f"{T_REL}/.gitkeep")):
        git("rm", "-q", P(f"{T_REL}/.gitkeep"))


def main_solutions_list(final):
    """Solved/Le Figaro/solutions_list.txt = the base list (reported ads) + every verified new solution,
    merged by date (stable: base lines keep their order within a day)."""
    rel = f"{S_REL}/solutions_list.txt"
    lines = [l for l in base_text(rel).split("\n") if l.strip()]
    lines += [solutions_line(ad) for ad, _ in all_ads(final) if not ad.get("pending")]
    refs = [l.split(" - ", 1)[0] for l in lines]
    if len(refs) != len(set(refs)):
        raise SystemExit("duplicate reference in the merged solutions list")
    lines.sort(key=lambda l: re.match(r"\d{8}", l).group(0))
    write(rel, "".join(l + "\n" for l in lines))


def solved_readme(final):
    rel = f"{S_REL}/README.md"
    text = base_text(rel)
    rows = all_ads(final)
    done = sum(1 for ad, _ in rows if not ad.get("pending"))
    pend = len(rows) - done
    sentence = (f"A one-line summary of every solution (`reference - \"plaintext\" - key`) is in "
                f"[solutions_list.txt](solutions_list.txt), including the {done} ads marked {FLAG}: they are solved but "
                f"not reported yet, and are also in [to be reported](<to be reported/README.md>), with their own list.")
    if pend:
        sentence += f" {pend} ads marked verification pending are added to both lists once their checks pass."
    old = ("A one-line summary of every reported solution (`reference - \"plaintext\" - key`) is in "
           "[solutions_list.txt](solutions_list.txt).")
    if old not in text:
        raise SystemExit("the solutions sentence of the Solved README changed; update render.py")
    text = text.replace(old, sentence, 1)
    lines = text.split("\n")
    fam_start = lines.index("| Family | Years | Ads | Cipher | Key (plain → cipher) |")
    fam_end = fam_start
    while lines[fam_end + 1].startswith("|"):
        fam_end += 1
    simple_row = next(i for i in range(fam_start, fam_end + 1) if lines[i].startswith("| [Simple keys]"))
    new_rows = []
    for fam in final["families"]:
        if fam["kind"] == "new":
            new_rows.append(f"| {FLAG} [{fam['name']}](#{anchor(fam['title'])}) | {fam['years']} | {len(fam['ads'])} | "
                            f"{fam['cipher_short']} | {fam['key_short']} |")
        else:
            for i in range(fam_start, fam_end + 1):
                if lines[i].startswith(f"| [{fam['row_label']}]"):
                    cells = lines[i].split(" | ")
                    base = re.match(r"\d+", cells[2]).group(0)
                    cells[2] = f"{base} (+{len(fam['ads'])} {FLAG})"
                    lines[i] = " | ".join(cells)
    lines[simple_row:simple_row] = new_rows
    sec = lines.index("### Simple keys")
    blocks = []
    for fam in final["families"]:
        if fam["kind"] != "new":
            continue
        blocks += [f"### {fam['title']}", "", f"{FLAG} Not reported yet. {fam['description'].strip()}", "",
                   f"The ads are in [to be reported/{fam['folder']}](<to be reported/{fam['folder']}/README.md>).", ""]
        if fam.get("key_table_md", "").strip():
            blocks += fam["key_table_md"].strip().split("\n") + [""]
    lines[sec:sec] = blocks
    head = lines.index("| # | Date | Reference | Family | Key | File |")
    start = end = head + 2
    while end < len(lines) and lines[end].startswith("| "):
        end += 1
    entries = []
    for r in lines[start:end]:
        ref = r.split(" | ")[2]
        entries.append(((re.match(r"\d{8}", ref).group(0), ref), r))
    for ad, fam in rows:
        name = fam["name"] if fam["kind"] == "new" else fam["row_cell_name"]
        fam_cell = f"{FLAG} [{name}](#{anchor(fam_anchor_title(fam))})"
        entries.append(((ad["ymd"], ad["ref"]), f"| 0 | {ad['date']} | {ad['ref']} | {fam_cell} | {key_cell(ad)} | "
                                                 f"[{ad['file']}](<to be reported/{fam['folder']}/{ad['file']}>) |"))
    entries.sort(key=lambda e: e[0])
    renum = []
    for i, (_, row) in enumerate(entries, 1):
        cells = row.split(" | ")
        cells[0] = f"| {i}"
        renum.append(" | ".join(cells))
    lines[start:end] = renum
    write(rel, "\n".join(lines))


def unsolved_readme(final):
    rel = f"{U_REL}/README.md"
    text = base_text(rel)
    gone = {ad["ref"] for fam in final["families"] for ad in fam["ads"]}
    lines = text.split("\n")
    head = lines.index("| # | Date | Reference | File |")
    start = end = head + 2
    while end < len(lines) and lines[end].startswith("| "):
        end += 1
    keep = [r for r in lines[start:end] if r.split(" | ")[2] not in gone]
    renum = []
    for i, row in enumerate(keep, 1):
        cells = row.split(" | ")
        cells[0] = f"| {i}"
        renum.append(" | ".join(cells))
    lines[start:end] = renum
    text = "\n".join(lines)
    text = re.sub(r"\(\d+ ads\)\.", f"({len(keep)} ads).", text, count=1)
    if gone:
        note = (f" {len(gone)} more solved on {final['solved_date']} are in "
                f"[Solved/Le Figaro/to be reported](<../Solved/Le Figaro/to be reported/README.md>).")
        text = text.replace("were moved to [Solved/Le Figaro](<../Solved/Le Figaro/README.md>).",
                            "were moved to [Solved/Le Figaro](<../Solved/Le Figaro/README.md>)." + note, 1)
    write(rel, text)


OWN_COMMITS = re.compile(r"^(Add \d+ newly solved Le Figaro|Save newly solved Le Figaro|Mark \d+ Le Figaro ads|"
                         r"Save \d+ newly solved Le Figaro|Add the \d+ new Le Figaro solutions)")


def guard():
    """Refuse to rebuild if anyone else committed to the files this script rebuilds from BASE
    (another session shares this clone)."""
    out = subprocess.run(["git", "-C", REPO, "log", "--format=%h%x09%s", f"{BASE}..HEAD", "--",
                          f"{S_REL}/README.md", f"{U_REL}/README.md", f"{S_REL}/solutions_list.txt", T_REL],
                         capture_output=True, text=True, check=True).stdout
    foreign = [l for l in out.splitlines() if l and not OWN_COMMITS.match(l.split("\t", 1)[1])]
    if foreign:
        raise SystemExit("Other commits touched the rebuilt files; merge them by hand first:\n" + "\n".join(foreign))


def main():
    guard()
    final = load_final(sys.argv[1])
    move_all(final)
    for fam in final["families"]:
        for ad in fam["ads"]:
            ad_report(final, fam, ad)
        family_readme(fam)
    tbr_readme(final)
    main_solutions_list(final)
    solved_readme(final)
    unsolved_readme(final)
    print(f"{sum(len(f['ads']) for f in final['families'])} ads in {len(final['families'])} family folders written")


main()
