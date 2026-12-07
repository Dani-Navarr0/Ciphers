import sys, time
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
from tele import NEW

homo = sys.argv[1] == "homo"
punct = sys.argv[2] == "punct"
passes = int(sys.argv[3])
steps = int(sys.argv[4])
lang = sys.argv[5] if len(sys.argv) > 5 else "french"
if punct:
    # map ; and ? to letters that the tokenizer treats as symbols
    texts = [" ".join(v.replace(";", "F").replace("?", "J")) for v in NEW.values()]
else:
    texts = [" ".join(v.replace(";", " ").replace("?", " ")) for v in NEW.values()]
t0 = time.time()
best = F.solve(texts, language=lang, homophonic=homo, passes=passes, steps=steps, seed=int(time.time()) % 1000)
for fit, key, plains, alphabet in best[:5]:
    print(round(fit, 1))
    for p in plains:
        print("   ", p)
print("time", round(time.time() - t0, 1))
