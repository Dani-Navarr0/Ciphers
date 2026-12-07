# Le Figaro work — handoff for the next session

Work folder of the 7 December 2026 round on the unsolved *Le Figaro* ads (Claude Code sessions with the
[Cipher Cracker Toolkit](https://github.com/Dani-Navarr0/Cipher-Cracker-Toolkit-CCT-)). Start here on a new
computer. The current numbers, the per-cluster state, every examined-but-unsolved ad with the solver's reason,
and the missing CCT use cases are in [STATUS.md](STATUS.md) (regenerate with `python -I gen_status.py`).

## State when this was saved (7 Dec 2026, ~17:15)

- **92 ads** are in `Solved/Le Figaro/to be reported/`, one folder per family:
  - **82 verified** by two independent checks: in both solutions lists, ready to report.
  - **10 marked *verification pending*** (M. D. G. family 5, Gand family 3, two L. C. 15 ads): their checks were
    interrupted when the run was stopped. **Do not report them before both checks pass.** They are not in the
    solutions lists.
- `Solved/Le Figaro/solutions_list.txt` has every verified solution (300 earlier + 82 new), merged by date.
  `to be reported/solutions_list.txt` has the 82 new ones (format `ref - "plaintext" - key`).
- 804 ads remain in `Le Figaro Unsolved`.
- Pushed to GitHub `main`. The Paradigm files in `Le Figaro Unsolved/Paradigm/` were added by another session.

## The user's rules (keep them)

1. **Commits: the user is the sole author.** Identity `DN <navarro.leiva.daniel@gmail.com>`, and **never** a
   `Co-Authored-By` line. Never amend or rewrite a commit that is already on GitHub without asking.
2. New solutions go to `Solved/Le Figaro/to be reported/<years> <name> family/` (+ `images/`), flagged 🚩, with the
   family README, the to-be-reported README and both solutions lists updated — `render.py` does all of it.
3. A reading counts only if **both** checks pass: a mechanical re-implementation of the key (scans checked) and an
   adversarial skeptic (could the key be fitted to noise? does it read in context?). Doubtful ones stay unsolved.
4. While solving, save and commit locally every ~5 minutes when something new is found, and post short updates.
5. Push only a state with nothing pending (`EXCLUDE_PENDING=1`), after the pre-push checks below.
6. Flag missing CCT use cases to the user (see STATUS.md).
7. **Open question for the user:** commits `a1b0427` and `24e7703` (older) still carry a `Co-Authored-By` line;
   the user was asked whether to rewrite them (needs a force push) and has not answered yet.

## Set up on a new computer

1. Clone this repo and the CCT side by side (the tools look for `../Cipher-Cracker-Toolkit-CCT-`; or set
   `CCT_DIR`). Build the CCT C engines (CCT menu 91 or its README). Python 3.10+ with numpy (set `PYTHON` if
   `python` is not the right one).
2. Read [BRIEF.md](BRIEF.md) (the brief every solver/verifier agent got; `<repo>` = your clone) and STATUS.md.

## Continue

**1. Finish the 10 pending checks.** Their solver results are in `journals/run2.jsonl` (labels
`solve:digits-1878` → families *M. D. G.* and *Gand*; `solve:LC15-late` → family *L. C. 15*). Run the two
verifier prompts of [workflows/run2-figaro-solve-round2b.js](workflows/run2-figaro-solve-round2b.js)
(`mechPrompt`, `skepPrompt`) on each family claim (the solver's family JSON from the journal, ads with
status ≠ unsolved). Give the agents the labels `verify-mech:<cluster>:<family>` and
`verify-skeptic:<cluster>:<family>` exactly (e.g. `verify-skeptic:digits-1878:M. D. G.`), copy the new run's
`journal.jsonl` to `journals/run3.jsonl` and add it to the `J` list in `save.sh`. `build_final.py` takes
verdicts from any run (same run first, else the newest), so the pending ads then become verified or go back to
unsolved automatically.

**2. Solve the clusters not done.** Interrupted: `P5P5`, `letters-1889-1893`. Never started:
`letters-1894-1900`, `mixed-1887-1900`, `transposition`, `letters-singles-left`, `13-family`, `AVRIL`.
Their refs and hints are in [workflows/clusters.json](workflows/clusters.json). The run-2 workflow script
re-runs them: set its constant `W` to this folder's local path and pass `{"clusters": [...]}` as args.
Partly read families worth finishing: L. C. 15 (six 1881-1882 ads use other symbols), SALAM 18780611,
One writer 18860127-U, the 1876-1878 2 S. / 24 J. / M. A. ads, the 1887-1888 digit ads (maybe a code).

**3. Save** (after any new result): `bash save.sh` (pull, build from all journals, render, stage; stops on any
error), review the new ads in `final.json` (fix the families-table texts and name clashes in `overrides.json`,
keyed `"cluster:family"`; `merge_into` joins a continuation to an existing new family; one-off keys go to
"Simple keys"), then `python -I check.py` (must print `problems 0`), then commit. The commit subject must start
like `Save N newly solved Le Figaro ads`, `Mark N Le Figaro ads as verified`, `Save N newly solved Le Figaro` or
`Add the N new Le Figaro solutions` (render.py's guard refuses to rebuild over other people's commits to the
rebuilt files and recognises these subjects as its own).

**4. Push:** `EXCLUDE_PENDING=1 bash save.sh`, `python -I check.py`, commit; then `git fetch`, check that
`origin/main` is an ancestor of `HEAD`, that `git log origin/main..HEAD` is all DN with no `Co-Authored-By`; then
`git push origin main` (no force).

## Files

| File | What |
|---|---|
| `README.md` | this handoff |
| `STATUS.md` | generated: pending readings, cluster states, unsolved reasons, CCT gaps |
| `BRIEF.md` | the brief given to solver and verifier agents (keys found in this round included) |
| `corpus.json`, `corpus.txt` | the 896 unsolved ads (date, reference, transcription) as of commit a1b0427 |
| `figlib.py` | helpers: corpus access, French/English words, 5-gram score, CCT C substitution annealer |
| `screen.py`, `screen_hits.tsv` | first cheap screen (Caesar, Atbash, reversal, numbers, solved family keys) |
| `build_final.py` | journals + `overrides.json` → `final.json` (accepted / pending / rejected per ad) and `review.json` |
| `render.py` | `final.json` → repo files (idempotent; rebuilds pages from base commit a1b0427) |
| `save.sh`, `check.py`, `gen_status.py` | save + stage, integrity check, status page |
| `overrides.json` | presentation fixes and family renames/merges |
| `final.json`, `review.json`, `status.txt` | latest build: saved ads; rejected readings and CCT gaps; per-ad states |
| `journals/run1.jsonl`, `journals/run2.jsonl` | every solver/verifier agent's structured result of the two runs |
| `workflows/*.js`, `workflows/clusters.json` | the two workflow scripts and the cluster definitions (refs, hints) |
| `agents/<cluster>/` | the agents' own scripts and text outputs (images and caches left out) |
| `extract_corpus.py`, `peek.py` | corpus extraction; transcript peek (needs the original session files) |
