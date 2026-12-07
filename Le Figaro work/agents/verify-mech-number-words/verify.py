"""Independent verifier: numbers = alphabet position + (h-1), h = heading number.
Written from the key_spec only (does not reuse the solver's code)."""
import json, re, sys

CORPUS = r"C:\Users\daniel.navarro\Documents\Figaro_work\corpus.json"
AZ = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
AZ25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"  # without W

CLAIMS = {
    "18980917": "5. T : OUB : ME. TUE. IMP : V : INSI.",
    "18990223": "3. PLEURE. AV : T : TA. CHERIT : SOU",
}


def decode(ct, alpha=AZ, shift=None):
    m = re.match(r"\s*(\d+)\.(.*)$", ct, re.S)
    h = int(m.group(1))
    body = m.group(2)
    k = h if shift is None else shift
    out = []
    # keep separators ':' and '.' as printed; numbers inside a word joined
    for piece in re.split(r"(\s*[:.]\s*)", body):
        if re.fullmatch(r"\s*[:.]\s*", piece or ""):
            out.append(piece)
            continue
        nums = piece.split()
        letters = []
        for n in nums:
            i = int(n) - k
            letters.append(alpha[i] if 0 <= i < len(alpha) else "?" + n + "?")
        lead = " " if piece.startswith(" ") else ""
        out.append(lead + "".join(letters))
    return f"{h}." + "".join(out), h


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def toks(s):
    return [t for t in re.split(r"[\s:.]+", s) if t]


corpus = {a["ref"]: a for a in json.load(open(CORPUS, encoding="utf-8"))}
for ref, claim in CLAIMS.items():
    ct = corpus[ref]["ct"]
    dec, h = decode(ct)
    dec25, _ = decode(ct, AZ25)
    print(ref, "ct :", ct)
    print(ref, "h  :", h)
    print(ref, "dec:", norm(dec))
    print(ref, "d25:", norm(dec25))
    print(ref, "clm:", claim)
    a, b = toks(dec), toks(claim)
    print(ref, "tokens equal:", a == b, "| separators equal:",
          re.sub(r"[^:.]", "", dec) == re.sub(r"[^:.]", "", claim))
    for i, (x, y) in enumerate(zip(a, b)):
        if x != y:
            print("   diff at", i, x, y)
    nums = [int(n) for n in re.findall(r"\d+", ct)[1:]]
    print(ref, "numbers used: min", min(nums), "max", max(nums),
          "distinct", sorted(set(nums)))
    print()

# Alternative shifts: show all 26-letter forward shifts for the two ads, to see
# how the heading shift compares (rough check, French word hits).
