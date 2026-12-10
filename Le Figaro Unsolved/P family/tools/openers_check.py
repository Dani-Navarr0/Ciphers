"""Independent check: P opening words, sorted alphabetically, = writing weekday Tue..Mon (V's order),
printed 0-1 day later. python -I openers_check.py [perms]"""
import datetime as dt, itertools, random, sys
ADS = [("18960624", "Abat"), ("18960625", "Achat"), ("18960626", "Agar"), ("18960708", "Avant"), ("18960709", "Achat"),
       ("18960710", "Amas"), ("18960712", "Avant"), ("18960714", "Abat"), ("18960719", "Aval"), ("18960723", "Achat"),
       ("18960728", "Avar"), ("18960729", "Achat")]
WORDS = sorted({w for _, w in ADS})                      # Abat Achat Agar Amas Aval Avant Avar
DAYS = ["Tue", "Wed", "Thu", "Fri", "Sat", "Sun", "Mon"]   # V: Abo..Ako
def pub(r): return dt.date(int(r[:4]), int(r[4:6]), int(r[6:]))
def wd(d): return (d.weekday() - 1) % 7                   # Tue = 0 ... Mon = 6
def score(order):
    m = {w: i for i, w in enumerate(order)}
    return sum(((wd(pub(r)) - m[w]) % 7) in (0, 1) for r, w in ADS)
print("alphabetical order:", " < ".join(WORDS))
for r, w in ADS:
    lag = (wd(pub(r)) - WORDS.index(w)) % 7
    print(f"  {r} printed {DAYS[wd(pub(r))]}  {w:6} = {DAYS[WORDS.index(w)]}  lag {lag} {'ok' if lag in (0, 1) else 'MISS'}")
obs = score(WORDS); print("fit:", obs, "of", len(ADS))
perms = int(sys.argv[1]) if len(sys.argv) > 1 else 100000
rng = random.Random(1); hits = 0
for _ in range(perms):
    o = WORDS[:]; rng.shuffle(o); hits += score(o) >= obs
print(f"random assignment of the 7 words to the 7 weekdays: p(fit >= {obs}) = {hits / perms:.5f} ({perms} shuffles)")
