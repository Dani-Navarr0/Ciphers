"""Own corpus-wide check: decode every lower-case letter word of every ad with the ANONYME key
(words whose letters are all in the key) and count how many decode to French/English words.
Also: key-structure observations and unicity-distance arithmetic."""
import sys, json, re, math
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

KEY = {"a": "S", "b": "P", "d": "I", "e": "N", "g": "T", "h": "R", "i": "O",
       "j": "U", "k": "V", "l": "E", "n": "C", "p": "M", "r": "A", "s": "L",
       "t": "D", "v": "G", "x": "J"}
corpus = json.load(open(r"C:\Users\daniel.navarro\Documents\Figaro_work\corpus.json", encoding="utf-8"))
rows = []
for ad in corpus:
    toks = re.findall(r"[A-Za-z]+", ad["ct"])
    cand = [t for t in toks if len(t) >= 2 and all(c.lower() in KEY for c in t)]
    if len(cand) < 3:
        continue
    decs = ["".join(KEY[c.lower()] for c in t) for t in cand]
    good = sum(1 for d in decs if F.is_word(d.lower()) or F.is_word(d))
    # also count tokens that are already words in clear (to separate clear text)
    clear = sum(1 for t in cand if F.is_word(t.lower()) or F.is_word(t))
    rows.append((good / len(cand), good, len(cand), clear, ad["ref"], " ".join(decs)[:90]))
rows.sort(reverse=True)
print("ads with >=3 tokens decodable by the key:", len(rows))
for r in rows[:15]:
    print(f"{r[0]:.2f} {r[1]:3d}/{r[2]:3d} clear-words={r[3]:3d} {r[4]}  {r[5]}")

# stricter: tokens of >=4 letters that are NOT already a clear word
rows2 = []
for ad in corpus:
    toks = re.findall(r"[A-Za-z]+", ad["ct"])
    cand = [t for t in toks if len(t) >= 4 and all(c.lower() in KEY for c in t)
            and not (F.is_word(t.lower()) or F.is_word(t))]
    if not cand:
        continue
    decs = ["".join(KEY[c.lower()] for c in t) for t in cand]
    good = [d for d in decs if F.is_word(d.lower()) or F.is_word(d)]
    rows2.append((len(good), len(cand), ad["ref"], " ".join(good)[:80]))
rows2.sort(reverse=True)
print("\nstrict (>=4 letters, not clear words): ads with candidates:", len(rows2))
for r in rows2[:12]:
    print(f"{r[0]:3d}/{r[1]:3d} {r[2]}  good: {r[3]}")

# key structure: cipher alphabet a..z over plain
A = "abcdefghijklmnopqrstuvwxyz"
print("cipher a..z -> plain:", "".join(KEY.get(c, "?") for c in A))
inv = {v: k for k, v in KEY.items()}
print("plain A..Z -> cipher:", "".join(inv.get(c, "?") for c in A.upper()))

# unicity distance arithmetic for simple substitution (Shannon 1949 style)
H_key = math.log2(math.factorial(26))
for D in (3.2, 3.5):
    print(f"log2(26!) = {H_key:.2f} bits; redundancy D = {D} bits/letter -> U = {H_key / D:.1f} letters")
