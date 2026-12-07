import runpy, sys, io, contextlib
from collections import Counter
sys.argv = ["uniqueness.py", "40000"]
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    ns = runpy.run_path("uniqueness.py")
sols, G = ns["sols"], ns["G"]
print("N=40000 solutions:", len(sols))
for i in range(len(G)):
    c = Counter("".join(s[n] for n in G[i]) for s in sols)
    print(i, ".".join(map(str, G[i])), dict(c.most_common(12)))
claimed = {0:'R',1:'E',2:'M',3:'U',4:'A',5:'S',7:'I',8:'T',9:'N',11:'P',13:'V',17:'Q',20:'C',24:'D'}
print("claimed key among solutions:", any(all(s[n]==claimed[n] for n in s) for s in sols))
