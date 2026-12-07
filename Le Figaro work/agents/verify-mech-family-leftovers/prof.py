import sys, time
sys.argv = ["verify0229.py", "30000"]
src = open("verify0229.py", encoding="utf-8").read()
cut = src.index("ONE FREED OCCURRENCE")
cut = src.rindex("\n", 0, cut)
exec(compile(src[:cut], "v", "exec"))
for wi, pi in [(8, 1), (0, 0)]:
    cw = [list(x) for x in CW]
    cw[wi][pi] = "#x"
    t = time.time()
    sols = search(cw, limit=2000)
    print(wi, pi, len(sols), round(time.time() - t, 2), sols[:3], flush=True)
