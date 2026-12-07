"""Skeptic check of the Jane family (18860906, 18860908): independent decode, rival rules, noise tests."""
import itertools
import random
import re
import sys

sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
by = {a["ref"]: a for a in F.corpus()}
ct6 = by["18860906-Jane"]["ct"]
ct8 = by["18860908-Jane"]["ct"]
print("CT6:", ct6)
print("CT8:", ct8)

# --- tokenisation (independent): body before final '— Jane.', numbers = digit runs ---
def body(ct):
    return ct.rpartition("—")[0]

b6 = body(ct6)
b8 = body(ct8).replace("1 1.46.", "11.46.", 1)
# word groups
w6 = [re.findall(r"\d+", w) for w in re.split(r"\s*[-—|]\s*", b6)]
w8 = [re.findall(r"\d+", w) for w in re.split(r"[\s-]+", b8)]
w6 = [w for w in w6 if w]
w8 = [w for w in w8 if w]
# 1925 is kept apart
w6 = [w for w in w6 if w != ["1925"]]
nums = [int(x) for w in w6 + w8 for x in w]
print("enciphered numbers:", len(nums), "distinct:", len(set(nums)))
print("values:", sorted(set(nums)))


def rule(n, k=0, dec=("A", "E", "I", "O", "U"), a25=True):
    if 1 <= n <= 24:
        return ALPHA[(n - k) % 26]
    if n == 25 and a25:
        return "A"
    t = n // 10
    if 3 <= t <= 7:
        return dec[t - 3]
    return "?"


def dec_words(ws, **kw):
    return " ".join("".join(rule(int(x), **kw) for x in w) for w in ws)

p6 = dec_words(w6)
p8 = dec_words(w8)
print("\nCLAIMED RULE")
print("06:", p6)
print("08:", p8)
s_claim = F.score(p6.replace(" ", "") + p8.replace(" ", ""))
print("5-gram score both:", round(s_claim, 1))
wds = (p6 + " " + p8).split()
print("words in dictionary: %d/%d" % (sum(F.is_word(w) for w in wds), len(wds)),
      "not:", [w for w in wds if not F.is_word(w)])

# --- rival rules: shift of consonants k ---
print("\nRIVAL consonant offsets (vowel decades fixed):")
for k in range(-3, 4):
    t = dec_words(w6, k=k) + " " + dec_words(w8, k=k)
    print(" k=%+d score %.1f  %s" % (k, F.score(t.replace(" ", "")), t[:70]))

print("\nRIVAL vowel-decade permutations (top 5 of 120):")
res = []
for perm in itertools.permutations("AEIOU"):
    t = dec_words(w6, dec=perm) + " " + dec_words(w8, dec=perm)
    res.append((F.score(t.replace(" ", "")), "".join(perm), t[:60]))
res.sort(reverse=True)
for r in res[:5]:
    print(" %.1f %s %s" % r)

# --- noise: shuffle numbers, same rule ---
random.seed(1)
sc = []
for _ in range(200):
    s = nums[:]
    random.shuffle(s)
    sc.append(F.score("".join(rule(n) for n in s)))
print("\nshuffled numbers, same rule: mean %.1f max %.1f (claimed %.1f)" % (sum(sc) / len(sc), max(sc), s_claim))

# --- how often does a consonant value used equal its position by chance? ---
cons_vals = sorted(v for v in set(nums) if 1 <= v <= 24)
print("distinct values 1-24 used:", cons_vals, "->", "".join(rule(v) for v in cons_vals))
