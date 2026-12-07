import runpy, sys
sys.argv = ["uniqueness.py", "20000"]
ns = runpy.run_path("uniqueness.py")
for i, s in enumerate(["VENDREDI","INQUIET","SERAI","PARI","ECRI","SUI","DUNE","TAIME"]):
    print(s, s in ns["cands"][i], ns["ok"](s))
