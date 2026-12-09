# tools

Scripts behind structure.md and lm_hypotheses.md. Run them from this folder with Python 3.10+ (no extra packages).

- `fetch_db.py` - fetches the decrypted ads of Didier Müller's database (one POST per year) into `decrypted.json`
  (about 1 MB, not kept in the repo; 2,877 ads on 9 Dec 2026).
- `v_ads.txt` - the 56 V ads, one per line (`ref | text`).
- `stems.py` - stem-level parse of the V ads: slot use, positions, stem bigrams.
- `lm_decode.py [restarts] [steps] [seed]` - word bigram model on `decrypted.json`, annealing over code-word
  meanings; writes `lm_results.json`.
- `lm_benchmark.py [couple] [year] [restarts] [steps] [seed]` - the control run on a known couple's decrypted ads.
- `lm_table.txt`, `lm_vreading_seed7.txt` - the V outputs quoted in lm_hypotheses.md (seeds 7 and 11, 24 restarts each).
- `lm_benchmark_Jean_1896.txt`, `lm_benchmark_Jean_1897.txt` - the two control runs.
- `lm_phrase.py` - phrase-level decoder (candidates = words + frequent 2-4-word formulas), P series support,
  joint P+V decoding under a page mapping (`--map identity|random:K|search|"aba=lar,..."`), phrase-coded control
  (`--control Jean 1897`). Uses the C annealer below; `--py` falls back to Python.
- `phr_anneal.c`, `phr_c.py` - the annealer in C (same scores as the Python one to floating-point precision;
  build: `python -m ziglang cc -O2 -o phr_anneal.exe phr_anneal.c`, or run `python phr_c.py`).
- `p_ads.py`, `p_ads.txt` - the 20 P ads (21 lines) and the check of their weekday, date and shift structure.
- `phr_report.py` - summary of the phrase-level runs; `phr_logs/` - the logs quoted in lm_hypotheses.md.
- `lm_results_seed7.json`, `lm_results_seed11.json` - the word-level runs (24 restarts each) behind lm_table.txt.
- `phr_logs/run_commands.txt` - the run commands and settings; `phr_logs/corpus_counts.txt` - corpus size and the
  formula counts quoted in lm_hypotheses.md; `phr_logs/c_vs_python_check.txt` - the C annealer's scores against
  the Python scorer; `phr_logs/phr_grid.txt`, `phr_grid_c.txt` - the command lists of the two run grids.
