"""P date words: check day 1 = 10 June 1896 against every publication date, with controls.
python -I p_dates.py
Control 1: scan every possible day-1 (1 May - 31 Aug 1896) and count date words landing in [pub-1, pub+7].
Control 2: Monte Carlo - replace each date word's consonant by a random one (17 choices) and count how often the
           result is as close to publication as observed (all 6 within [pub-1, pub+4] and >= 2 exactly on pub date)."""
import datetime as dt, random
CONS = "bcdfgjklmnprstvxz"
OBS = [("18960630", "bado"), ("18960702", "bajo"), ("18960702", "balo"), ("18960704", "balo"), ("18960704", "bamo"), ("18960704", "baro")]
def n(w): return 18 + 17 * "aeio".index(w[1]) + CONS.index(w[2])
def pub(r): return dt.date(int(r[:4]), int(r[4:6]), int(r[6:8]))
D1 = dt.date(1896, 6, 10)
for r, w in OBS:
    d = D1 + dt.timedelta(n(w) - 1)
    print(f"{r} {w}: day {n(w)} -> {d:%a %d %b}, published {pub(r):%a %d %b}, diff {(d - pub(r)).days:+d}")
print("day-1 candidates with all 6 date words in [pub-1, pub+7]:")
for k in range(0, 123):
    d1 = dt.date(1896, 5, 1) + dt.timedelta(k)
    ok = sum(-1 <= ((d1 + dt.timedelta(n(w) - 1)) - pub(r)).days <= 7 for r, w in OBS)
    if ok == 6: print("  ", d1.strftime("%a %d %b"))
rng = random.Random(0); N = 200000; hits = 0
for _ in range(N):
    diffs = [((D1 + dt.timedelta(18 + rng.randrange(17) - 1)) - pub(r)).days for r, w in OBS]
    if all(-1 <= x <= 4 for x in diffs) and sum(x == 0 for x in diffs) >= 2: hits += 1
print(f"Monte Carlo (random consonants, day 1 fixed): P(as close as observed) = {hits / N:.5f} ({hits}/{N})")
# a+date reading of aba?o (abado, abago, abalo)
print("aba?o read as a + ba?o date:")
for r, w in [("18960630", "abado"), ("18960702", "abago"), ("18960704", "abago"), ("18960704", "abalo"), ("18960707", "abalo"), ("18960708", "abalo")]:
    d = D1 + dt.timedelta(n(w[1:]) - 1)
    print(f"  {r} {w}: {d:%a %d %b}, diff to publication {(d - pub(r)).days:+d}")
