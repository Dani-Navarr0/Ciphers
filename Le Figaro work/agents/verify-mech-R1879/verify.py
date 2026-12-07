# Independent verifier for R family 1879 (variable-length digit code, 0 = escape).
# Written from the key_spec only; reads ciphertext straight from corpus.json.
import json, re, sys

CORPUS = r"C:\Users\daniel.navarro\Documents\Figaro_work\corpus.json"

SINGLE = {"1": "C", "2": "D", "3": "A", "5": "B", "6": "O", "7": "I", "8": "F", "9": "E"}
ZERO = {"1": "G", "2": "J", "3": "L", "4": "M", "5": "N", "6": "P", "7": "Q", "8": "R", "9": "S"}
ZZ = {"1": "T", "2": "U", "3": "V"}


def parse(group):
    """Return (letters, list of problems, list of codes)."""
    out, probs, codes = [], [], []
    i = 0
    while i < len(group):
        ch = group[i]
        if ch.isalpha():
            out.append(ch.upper()); codes.append(ch); i += 1; continue
        if ch != "0":
            if ch in SINGLE:
                out.append(SINGLE[ch]); codes.append(ch)
            else:
                out.append("?"); probs.append(f"single {ch} undefined at {i}"); codes.append(ch)
            i += 1; continue
        # ch == '0'
        if i + 1 >= len(group):
            out.append("?"); probs.append("trailing 0"); codes.append("0"); i += 1; continue
        nx = group[i + 1]
        if nx != "0":
            if nx in ZERO:
                out.append(ZERO[nx]); codes.append("0" + nx)
            else:
                out.append("?"); probs.append(f"0{nx} undefined"); codes.append("0" + nx)
            i += 2; continue
        # '00'
        if i + 2 >= len(group):
            out.append("?"); probs.append("trailing 00"); codes.append("00"); i += 2; continue
        nn = group[i + 2]
        if nn in ZZ:
            out.append(ZZ[nn]); codes.append("00" + nn)
        else:
            out.append("?"); probs.append(f"00{nn} undefined"); codes.append("00" + nn)
        i += 3
    return "".join(out), probs, codes


# Per-ad handling decided from key_spec: which printed tokens are clear, which groups to join.
# Clear tokens: words with 2+ letters (town names), 'R.', and specified numerals.
CLEAR_NUMS = {
    "18790123-11": {"11.", "22.", "44.", "66.", "55.", "88.", "99.", "77.00.", "222.", "444."},
    "18790213": {"11", "22", "44", "66", "55", "88"},
    "18790727": {"1000"},
    "18790625": {"1"},
}
# joins: list of (sequence of printed tokens) to be concatenated. Drop capitals are also joins.
JOINS = {
    "18790130": [["04305", "019"]],
    "18790213": [["0", "37", "03039"]],
    "18790227-9": [["9", "10857"], ["8701", "30", "86"]],
    "18790424": [["0", "4909"], ["53", "70990809"]],
    "18790311a": [["09", "001"]],
    "18790306": [["0", "0399520827"]],
    "18790313": [["3", "030870039"]],
    "18790406": [["0", "990837"]],
    "18790502": [["2", "60505909"]],
}
# 18790320: drop capital 0 + small 0 -> one is superfluous: read 0033709 alone
DROP = {"18790320": [["0", "0033709"]]}  # replace by "0033709"

# transcription corrections claimed by solver (checked separately on scan)
CORR = {
    "18790311a": [("0390505909", "0890505909")],
    "18790406": [("097[?]", "097x"), ("4900208909", "h900208909")],
}


def is_clear_word(tok):
    t = tok.rstrip(".")
    return bool(t) and any(c.isalpha() for c in t) and not re.fullmatch(r"[0-9hx\[\]?]+", t)


def decode_ad(ref, ct, apply_corr=True):
    toks = ct.split()
    if apply_corr:
        for a, b in CORR.get(ref, []):
            toks = [b if t == a else t for t in toks]
    # apply drop handling
    for seq in DROP.get(ref, []):
        for k in range(len(toks) - len(seq) + 1):
            if toks[k:k + len(seq)] == seq:
                toks = toks[:k] + ["0033709"] + toks[k + len(seq):]
                break
    # apply joins (match token texts with trailing punctuation stripped)
    for seq in JOINS.get(ref, []):
        for k in range(len(toks) - len(seq) + 1):
            if [t.rstrip(".") for t in toks[k:k + len(seq)]] == seq:
                toks = toks[:k] + ["".join(toks[k:k + len(seq)])] + toks[k + len(seq):]
                break
        else:
            print("  JOIN NOT FOUND", ref, seq)
    out, info = [], []
    for t in toks:
        if t in CLEAR_NUMS.get(ref, set()) or t in ("R.", "\ufffd", "-", "\u2014") or is_clear_word(t):
            out.append(t)
            continue
        core = t.rstrip(".")
        punct = t[len(core):]
        if re.fullmatch(r"[0-9hx]+", core):
            w, probs, codes = parse(core)
            out.append(w + punct)
            info.append((core, w, "-".join(codes), probs))
        else:
            out.append("<" + t + ">")
    return " ".join(out), info


if __name__ == "__main__":
    corpus = {a["ref"]: a for a in json.load(open(CORPUS, encoding="utf-8"))}
    refs = sys.argv[1:] or [r for r in corpus if r.startswith("1879") and r in (
        "18790123-11 18790130 18790213 18790227-9 18790304 18790306 18790311a 18790313 18790320 18790328 "
        "18790406 18790424 18790502 18790516 18790625 18790727 18790812-SigneR 18790829-SigneR 18791005-SigneR").split()]
    for r in refs:
        ct = corpus[r]["ct"]
        raw0, _ = decode_ad(r, ct, apply_corr=False)
        raw, info = decode_ad(r, ct)
        print("==", r)
        print("  CT :", ct)
        print("  RAW(no corr):", raw0)
        print("  RAW(corr)   :", raw)
        for core, w, codes, probs in info:
            flag = "  !! " + "; ".join(probs) if probs else ""
            print(f"     {core:>16} -> {w:<14} [{codes}]{flag}")
