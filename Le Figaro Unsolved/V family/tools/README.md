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
