"""Hypothesis D: every letter = two digits (00-99); odd-length tokens lost a leading 0 (or start with a 1-digit code)."""
import collections
from common import *
data = ad_tokens()
codes = collections.Counter()
for ref, t in data:
    line = []
    for w in t:
        w = w.replace("?", "x")
        if len(w) % 2:
            w = "0" + w
        p = [w[i:i + 2] for i in range(0, len(w), 2)]
        codes.update(p)
        line.append(".".join(p))
    print(ref, "  ".join(line))
print(len(codes), sum(codes.values()))
print(" ".join("%s:%d" % kv for kv in sorted(codes.items(), key=lambda x: -x[1])))
print("by first digit:")
for d in "0123456789":
    print(d, " ".join("%s:%d" % (c, n) for c, n in sorted(codes.items()) if c[0] == d))
