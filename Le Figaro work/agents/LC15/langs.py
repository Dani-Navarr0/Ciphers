import sys, re
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

refs = ["18810816-LC15", "18810830-LC15", "18810918-LC15", "18810928-LC15", "18811018-LC15", "18820702-LC15"]
texts = [re.sub(r"^.*?15\.\s*(—\s*)?", "", a["ct"]).lower() for a in F.ads(refs)]
for lang in sys.argv[1].split(","):
    for rev in (False, True):
        tt = [t[::-1] for t in texts] if rev else texts
        try:
            best = F.solve(tt, language=lang, homophonic=False, passes=3, steps=600_000)
        except Exception as e:
            print(lang, "error", e)
            break
        fit, key, plains, alphabet = best[0]
        print(lang, "rev" if rev else "fwd", round(fit, 1), " | ".join(plains), flush=True)
