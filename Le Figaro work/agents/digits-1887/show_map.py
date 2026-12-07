import sys
sys.argv = [sys.argv[0], "french"] + sys.argv[1:]
import numpy as np
src = open(__file__.replace("show_map.py", "lossy_ngram.py")).read().split("if __name__")[0]
exec(src)
for m in sys.argv[2:]:
    f = np.array([int(c) for c in m])
    s, per = score(f, True)
    print("score", round(s, 1), " ".join("%d:%s" % (d, "".join(chr(65 + i) for i in range(26) if f[i] == d)) for d in range(10)))
    for ref, t in ad_tokens():
        print(" ", ref, " ".join(viterbi(f, [int(c) for c in w]) if "?" not in w else w for w in t))
