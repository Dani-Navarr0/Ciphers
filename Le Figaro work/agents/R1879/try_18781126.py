"""Quick tests on 18781126 (48 digits, signed '2.'): parse structures and free-key annealing.
Purpose: rule in/out the R1879 0-escape structure with another key. Short text, so any free-key
result is NOT evidence by itself (see brief evidence standard)."""
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

ct = "045091300108295821732161640293202610328181045902"
print(len(ct), "digits; digit counts:", {d: ct.count(d) for d in "0123456789"})


def parse0(s):
    out, i = [], 0
    while i < len(s):
        if s[i] != "0":
            out.append(s[i]); i += 1
        elif i + 1 < len(s) and s[i + 1] != "0":
            out.append(s[i:i + 2]); i += 2
        else:
            out.append(s[i:i + 3]); i += 3
    return out

toks = parse0(ct)
print("0-escape parse:", len(toks), toks)
# map each code to a distinct letter-like symbol for the annealer
codes = sorted(set(toks))
sym = "abcdefghijklmnopqrstuvwxyz"
m = {c: sym[i] for i, c in enumerate(codes)}
text = "".join(m[t] for t in toks)
print("symbols:", text, "distinct", len(codes))
best = F.solve([text], language="french", homophonic=False, passes=4, steps=300_000, letters_only=True)
for fit, key, plains, alpha in best[:4]:
    print(round(fit, 1), plains[0])

# pairs reading (24 two-digit numbers)
pairs = [ct[i:i + 2] for i in range(0, len(ct), 2)]
print("pairs:", pairs)
best = F.solve([" ".join(pairs)], language="french", homophonic=False, passes=4, steps=300_000)
for fit, key, plains, alpha in best[:4]:
    print(round(fit, 1), plains[0])
