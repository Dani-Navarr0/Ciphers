from collections import Counter
from common import FAM
for fams in (["24J"], ["MA"], ["24J", "MA"], ["2S"], ["bonjour"]):
    c = Counter()
    for f in fams:
        for t in FAM[f]:
            c.update(ch.lower() for ch in t if ch.isalnum())
    n = sum(c.values())
    print(fams, n, " ".join(f"{k}:{v}" for k, v in c.most_common()))
