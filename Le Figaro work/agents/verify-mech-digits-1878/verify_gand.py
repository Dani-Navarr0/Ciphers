# Independent verifier for the "Gand" family (1878-1879): A-Z (no W) -> 7..31.
# Written from scratch; does not use the solver's scripts.
import json, re, sys

CORPUS = r"C:\Users\daniel.navarro\Documents\Figaro_work\corpus.json"
ALPHA = "ABCDEFGHIJKLMNOPQRSTUVXYZ"  # 25 letters, no W
NUM2L = {i + 7: ch for i, ch in enumerate(ALPHA)}

REFS = ["18781214", "18781227", "18790115"]
CLAIMED = {
    "18781214": "ALL MY HEART ALL MY LOVE. — 8471.",
    "18781227": "GAND VENDR. MIL. BA.. ARD. 4718.",
    "18790115": "GAND JEUDI PROBABLC M I L BA 7184.",
}
SIGS = {"8471", "4718", "7184"}


def segs(s):
    """All segmentations of a digit string into numbers 7..31 (1-2 digits, no leading 0)."""
    if s == "":
        return [[]]
    out = []
    for L in (1, 2):
        if len(s) >= L:
            part = s[:L]
            if part[0] == "0":
                continue
            v = int(part)
            if 7 <= v <= 31:
                for rest in segs(s[L:]):
                    out.append([v] + rest)
    return out


def load():
    data = json.load(open(CORPUS, encoding="utf-8"))
    if isinstance(data, dict):
        data = list(data.values()) if not "ref" in data else [data]
    return {d["ref"]: d for d in data if d.get("ref") in REFS}


def main():
    ads = load()
    for ref in REFS:
        ct = ads[ref]["ct"]
        print("=" * 70)
        print(ref, "CT:", ct)
        # split into tokens keeping punctuation/spaces
        parts = re.split(r"(\d+)", ct)
        out = []
        detail = []
        for p in parts:
            if p.isdigit():
                if p in SIGS:
                    out.append(p)
                    detail.append((p, "SIGNATURE (tag)"))
                    continue
                ss = segs(p)
                if len(ss) == 0:
                    out.append("<" + p + ":NOSEG>")
                    detail.append((p, "NO SEGMENTATION"))
                else:
                    readings = ["".join(NUM2L[v] for v in s) for s in ss]
                    out.append(readings[0] if len(ss) == 1 else "{" + "|".join(readings) + "}")
                    detail.append((p, "; ".join(" ".join(map(str, s)) + " = " + r for s, r in zip(ss, readings)) + f"  [{len(ss)} seg]"))
            else:
                out.append(p)
        dec = "".join(out)
        print("MINE   :", dec)
        print("CLAIMED:", CLAIMED[ref])
        for d in detail:
            print("   ", d[0], "->", d[1])
        # token comparison: compare alphanumeric tokens
        mt = re.findall(r"[A-Z0-9{}|<>:]+", dec)
        ctoks = re.findall(r"[A-Z0-9]+", CLAIMED[ref])
        print("  my tokens     :", mt)
        print("  claimed tokens:", ctoks)
        print("  token match   :", mt == ctoks)
        # punctuation comparison (non-alnum skeleton)
        sk_m = re.sub(r"[A-Z0-9]+", "#", dec)
        sk_c = re.sub(r"[A-Z0-9]+", "#", CLAIMED[ref])
        print("  skeleton mine :", repr(sk_m))
        print("  skeleton claim:", repr(sk_c))


if __name__ == "__main__":
    main()
