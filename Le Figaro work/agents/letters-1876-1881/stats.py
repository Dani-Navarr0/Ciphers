from lib import *
from collections import Counter
from enc import ENC

for ref, txt in ENC.items():
    s = "".join(c for c in txt.upper() if c.isalpha())
    c = Counter(s)
    n = len(s)
    ioc = sum(v * (v - 1) for v in c.values()) / (n * (n - 1))
    print(ref, n, f"IoC={ioc:.3f}", "distinct", len(c), " ".join(f"{k}{v}" for k, v in c.most_common()))
