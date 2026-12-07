import sys, re, collections, os, math
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

REFS = "18870814 18870821 18870904 18870912 18870920 18880809 18880817 18880824 18880901 18880914 18880921".split()
CCT = r"C:\Users\daniel.navarro\Documents\Cipher-Cracker-Toolkit-CCT-"
SOLVED = r"C:\Users\daniel.navarro\Documents\Ciphers\Solved\Le Figaro"


def ad_tokens():
    out = []
    for a in F.ads(REFS):
        t = re.findall(r"[0-9g\[\]?]+", a["ct"])
        t = [w.replace("[?]", "?").replace("g", "9") for w in t]
        out.append((a["ref"], t))
    return out


def domain_counts():
    """French word counts from the plaintexts of solved Figaro ads."""
    c = collections.Counter()
    for fn in [os.path.join(SOLVED, "solutions_list.txt"), os.path.join(SOLVED, "to be reported", "solutions_list.txt")]:
        if not os.path.exists(fn):
            continue
        for line in open(fn, encoding="utf-8"):
            m = re.search(r'"(.*)"', line)
            if not m:
                continue
            txt = F.strip_accents(m.group(1)).upper()
            txt = re.sub(r"\[[^\]]*\]", "", txt)
            for w in re.findall(r"[A-Z]+", txt):
                c[w] += 1
    return c


def word_probs(n_general=28000, domain_weight=0.5, lang="french"):
    gen = [w.strip().upper() for w in open(os.path.join(CCT, "Dictionaries", lang + ".txt"), encoding="utf-8")][:n_general]
    gen = [w for w in gen if w.isalpha() and w.isascii()]
    H = sum(1.0 / (r + 1) for r in range(len(gen)))
    p = collections.defaultdict(float)
    for r, w in enumerate(gen):
        p[w] += (1 - domain_weight) * (1.0 / (r + 1)) / H
    if domain_weight > 0:
        dc = domain_counts()
        tot = sum(dc.values())
        for w, n in dc.items():
            p[w] += domain_weight * n / tot
    return dict(p)
