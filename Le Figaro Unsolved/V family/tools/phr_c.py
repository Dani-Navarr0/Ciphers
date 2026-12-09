"""C-backed replacement for lm_phrase.anneal_phrase (same inputs, same output structure), via phr_anneal.exe.

build(): compiles phr_anneal.c with zig (python -m ziglang cc), using the Python that has ziglang installed.
anneal_c(ads, lm, cands, restarts, steps, seed, lam, keymap=None) -> (keys, results best first)
score_assign(ads, lm, lam, keymap, assign) -> Python-side total score of an assignment (for cross-checking)."""
import collections
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
EXE = os.path.join(HERE, "phr_anneal.exe")
ZIG_PYTHON = sys.executable   # a Python with ziglang installed (python -m pip install ziglang)


def build():
    subprocess.run([ZIG_PYTHON, "-m", "ziglang", "cc", "-O2", "-o", EXE, os.path.join(HERE, "phr_anneal.c")],
                   check=True)
    return EXE


def _vocab(lm, ads, cands):
    words = set(lm.uni) | {"<s>", "</s>", "<unk>"}
    for _, toks in ads:
        words.update(t for t in toks if not t.startswith("@"))
    for c in cands:
        words.update(c)
    for (a, b) in lm.bi:
        words.add(a); words.add(b)
    wid = {w: i for i, w in enumerate(sorted(words))}
    return wid


def write_input(path, ads, lm, cands, restarts, steps, seed, lam, keymap, t0=3.0, t1=0.05):
    keymap = keymap or {}
    key_of = lambda t: keymap.get(t, t)
    keys = sorted({key_of(t) for _, toks in ads for t in toks if t.startswith("@")})
    kid = {k: i for i, k in enumerate(keys)}
    wid = _vocab(lm, ads, cands)
    V = len(wid)
    uni = [0] * V; ctx = [0] * V; follow = [0] * V; cont = [0] * V
    for w, n in lm.uni.items(): uni[wid[w]] = n
    for w, n in lm.ctx.items(): ctx[wid[w]] = n
    for w, n in lm.follow.items(): follow[wid[w]] = n
    for w, n in lm.cont.items(): cont[wid[w]] = n
    # candidates: unigrams first (the C code draws the initial assignment from the first NUNI)
    uni_c = [c for c in cands if len(c) == 1]
    cands_ordered = uni_c + [c for c in cands if len(c) > 1]
    out = []
    out.append(f"{V} {lm.V} {lm.d} {len(lm.bi)}")
    out.append(" ".join(map(str, uni))); out.append(" ".join(map(str, ctx)))
    out.append(" ".join(map(str, follow))); out.append(" ".join(map(str, cont)))
    out.append("\n".join(f"{wid[a]} {wid[b]} {n}" for (a, b), n in lm.bi.items()))
    out.append(f"{wid['<s>']} {wid['</s>']} {wid['<unk>']}")
    out.append(str(len(ads)))
    for _, toks in ads:
        ids = [-(kid[key_of(t)] + 1) if t.startswith("@") else wid[t] for t in toks]
        out.append(f"{len(ids)} " + " ".join(map(str, ids)))
    out.append(str(len(cands_ordered)))
    for c in cands_ordered:
        out.append(f"{len(c)} " + " ".join(str(wid[w]) for w in c))
    out.append(f"{len(uni_c)} {len(keys)}")
    out.append(f"{restarts} {steps} {seed} {lam} {t0} {t1}")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    return keys, cands_ordered


def anneal_c(ads, lm, cands, restarts, steps, seed, lam, keymap=None, log=None):
    if not os.path.exists(EXE):
        build()
    fd, inp = tempfile.mkstemp(suffix=".txt", dir=HERE); os.close(fd)
    outp = inp + ".out"
    try:
        keys, cands_ordered = write_input(inp, ads, lm, cands, restarts, steps, seed, lam, keymap)
        subprocess.run([EXE, inp, outp], check=True)
        results = []
        for r, line in enumerate(open(outp, encoding="utf-8")):
            parts = line.split()
            score = float(parts[0])
            assign = {k: " ".join(cands_ordered[int(x)]) for k, x in zip(keys, parts[1:])}
            results.append({"restart": r, "score": score, "assign": assign})
            if log:
                log(f"restart {r}: best {score:.1f}")
    finally:
        for p in (inp, outp):
            if os.path.exists(p):
                os.remove(p)
    results.sort(key=lambda x: -x["score"])
    return keys, results


def score_assign(ads, lm, lam, keymap, assign):
    """Python-side score of an assignment {key: 'word word'} for cross-checking the C scorer."""
    keymap = keymap or {}
    total = 0.0
    for _, toks in ads:
        s = ["<s>"]; extra = 0
        for t in toks:
            if t.startswith("@"):
                ph = assign[keymap.get(t, t)].split(" ")
                s += ph; extra += len(ph) - 1
            else:
                s.append(t)
        s.append("</s>")
        total += lam * extra
        for a, b in zip(s, s[1:]):
            if a == "<unk>" or b == "<unk>":
                continue
            total += lm.logp(a, b)
    return total


if __name__ == "__main__":
    build()
    print("built", EXE)
