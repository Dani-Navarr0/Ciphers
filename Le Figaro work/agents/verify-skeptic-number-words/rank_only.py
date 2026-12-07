import sys
sys.argv = [sys.argv[0], "90731", "0"]
import patsearch as P
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
sols, _ = P.search(P.WORDS, deadline=60)
scored = sorted(((F.score(s.replace(" ", "")), s) for s in sols), reverse=True)
for i, (sc, s) in enumerate(scored[:20]):
    print("R", i + 1, round(sc, 1), s)
