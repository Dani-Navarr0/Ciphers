"""Is the 18750923-5 key forced? Enumerate every injective number->letter key under which ALL
enciphered groups of 18750923-5 are French words (allowing a dropped final S and one elided
letter like T' D' L'), using the CCT French frequency word list (top N words).
"""
import sys, time

WL = r"C:\Users\daniel.navarro\Documents\Cipher-Cracker-Toolkit-CCT-\Dictionaries\french.txt"
N = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
WITH_HEAD = (sys.argv[2] != "nohead") if len(sys.argv) > 2 else True

words = []
with open(WL, encoding="utf-8", errors="replace") as f:
    for line in f:
        w = line.strip().upper()
        if w.isalpha() and w.isascii():
            words.append(w)
        if len(words) >= N:
            break
W = set(words)

def ok(s):
    if s in W or s + "S" in W:
        return True
    if len(s) > 1 and s[0] in "TMSLDNJC" and (s[1:] in W or s[1:] + "S" in W):
        return True
    return False

groups = ["13.1.9.24.0.1.24.7", "7.9.17.3.7.1.8", "1.0.4.7", "11.4.0.7", "1.20.0.7",
          "5.3.7", "24.3.9.1", "8.4.7.2.1"]
if WITH_HEAD:
    groups[2] = "5.1.0.4.7"
G = [[int(x) for x in g.split(".")] for g in groups]

ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
# candidate strings for each group: same length, same repetition pattern, passes ok()
cands_all = set()
for w in W:
    cands_all.add(w)
    if w.endswith("S"):
        cands_all.add(w[:-1])
    for c in "TMSLDNJC":
        cands_all.add(c + w)
        if w.endswith("S"):
            cands_all.add(c + w[:-1])

def pattern(seq):
    m = {}
    return tuple(m.setdefault(x, len(m)) for x in seq)

cands = []
for g in G:
    p = pattern(g)
    cs = [s for s in cands_all if len(s) == len(g) and pattern(s) == p and ok(s)]
    cands.append(cs)
order = sorted(range(len(G)), key=lambda i: len(cands[i]))
print("words:", len(W), " candidates per group:", [len(c) for c in cands])

sols = []
t0 = time.time()

def bt(k, key, used):
    if k == len(order):
        sols.append(dict(key)); return
    i = order[k]
    g = G[i]
    for s in cands[i]:
        newk = {}
        good = True
        for n, ch in zip(g, s):
            cur = key.get(n) or newk.get(n)
            if cur is None:
                if ch in used or ch in newk.values():
                    good = False; break
                newk[n] = ch
            elif cur != ch:
                good = False; break
        if not good:
            continue
        key.update(newk); used.update(newk.values())
        bt(k + 1, key, used)
        for n in newk:
            used.discard(newk[n]); del key[n]

bt(0, {}, set())
print("solutions:", len(sols), " time %.1fs" % (time.time() - t0))
def show(key):
    return " ".join("".join(key[n] for n in g) for g in G)
for s in sols[:40]:
    print(" ", show(s))
