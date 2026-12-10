# second_word.py: for every V ad, decode the second word as a date (ba?o/be?a/bi?u/bo?i) and compare with the
# publication date. Shows which ads 11 Aug - 17 Sept fail, before and after reading 'bign' as 'bigu'.
# usage: python -I second_word.py [--fix]
import re, sys, datetime as dt
VADS = __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "v_ads.txt")
CONS = "bcdfgjklmnprstvxz"; D1 = dt.date(1896, 7, 19)
fix = "--fix" in sys.argv
ok = bad = 0
for l in open(VADS, encoding="utf-8"):
    ref, t = [x.strip() for x in l.split("|", 1)]
    pub = dt.date(int(ref[:4]), int(ref[4:6]), int(ref[6:8]))
    if not (dt.date(1896, 8, 11) <= pub <= dt.date(1896, 9, 17)): continue
    toks = [w.lower() for w in re.findall(r"[A-Za-zÀ-ÿ]+", t)][1:]
    if fix: toks = ["bigu" if w == "bign" else w for w in toks]
    w = toks[1] if len(toks) > 1 else ""
    m = re.fullmatch(r"b([aeio])([%s])[aeiou]" % CONS, w)
    if m:
        d = D1 + dt.timedelta(18 + 17 * "aeio".index(m.group(1)) + CONS.index(m.group(2)) - 1)
        res = "= pub" if d == pub else f"!= pub ({d})"
    else:
        d = None; res = "not a date word"
    ok += res == "= pub"; bad += res != "= pub"
    print(f"{ref} {pub.strftime('%a')} 2nd word {w!r}: {res}")
print(f"second word = publication date: {ok} of {ok + bad}")
