"""multi_lang.py "ciphertext" [homo] : anneal in several languages, print the best of each."""
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
sys.stdout.reconfigure(encoding="utf-8")
import figlib as F

ct = sys.argv[1]
homo = len(sys.argv) > 2 and sys.argv[2] == "1"
langs = sys.argv[3].split(",") if len(sys.argv) > 3 else ["french", "english", "german", "italian", "spanish", "portuguese", "dutch", "polish"]
for lang in langs:
    best = F.solve([ct], language=lang, homophonic=homo, passes=4, steps=500_000)
    fit, key, plains, alphabet = best[0]
    print("%-10s %7.1f  %s" % (lang, fit, F.lay_over([ct], plains)[0]))
