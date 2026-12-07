"""Independent mechanical check of the claimed N. D. J. readings (Le Figaro 1879-1883).

Own decoder, written from the key_spec only (no solver code reused):
  * ciphertext loaded from corpus.json;
  * clear parts marked by hand below (CLEAR), as given in key_spec;
  * every other letter/digit is a cipher symbol; key = DEC below; documented printer error 'o' -> '0';
  * the claimed raw_decryption is aligned with the ciphertext token by token (whitespace split) and char by char:
    cipher symbol <-> one letter (or '?'), every non-symbol char must be identical;
  * an independent exact Viterbi over the letter options (French 5-gram model of the CCT) gives my own
    choice for every two-letter symbol, and the disagreements with the claim are listed.
Run: C:\\Python314\\python.exe verify.py
"""
import json
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")

DEC = {"1": "EV", "2": "LT", "3": "NH", "4": "C", "5": "I", "6": "UF", "7": "DP", "8": "OJ", "9": "BQ",
       "0": "R", "n": "A", "d": "M", "j": "S"}
PRINTER = {"o": "0"}

# Clear (not enciphered) substrings: (substring, occurrence anchored at 'start' or 'end').
CLEAR = {
    "18790603-NDJ": [("N. D. J. —", "start")],
    "18790606-NDJ": [("N. D. J.", "start")],
    "18800322": [("DJA.", "end")],
    "18810424": [("6h.", "end")],
    "18820211": [("M", "start")],
}

CLAIM = {
    "18790603-NDJ": "N. D. J. — PARLE B. TRISTE, ECRIS A CAMBRAI, RUE S. J,EAN MARDI ET, V,DRDI. J,E T,ADORE.",
    "18790606-NDJ": "N. D. J. RIEN. B ?,?? ?, AIMERAINSI B, MOUBLIE?.",
    "18800322": "MAIMESTU B? MOIJ. ESUISTOUTAF, AITF, OUDEMADJA.",
    "18810414": "COMMESIJ, ETAV, AISL, A, MADJ, A, TEV, OIS TAD TEBAISE.",
    "18810424": "Q, UEL, ETEMP, SDURE L, OINDEMAJ, ADOREE! A L, DI 6h.",
    "18820211": "M ERCIDELAL; ET MOIAUSSIJ; AD ETJ, EBAISEMADJ, A.",
    "18820405": "TUES TOUJ, MADJ, A TEL, AI J, E P, AS BIENP, ROUV, E J, EUDI.",
    "18820407-2": "T A P, ETITEF, EM. T'A D. ET COUV, RE TA ?, ??. AIMEE D'ARD. BAIS.",
    "18820415": "J, EBRUL, EDETEL, EP, ROUV, ERENC ACOUP, SDEBAIS.",
    "18820812": "J, EV, AISBIENJ, E. T'A...TROP, TEDESIREP, L, USENNCORE.",
    "18830327": "P, ARTIARE?? SANSTEREV, MARDI ? ? ?, MIL, L, EBAIS.",
    "18831115": "J, EBRUL, EDETEREV, OIR AH, Q, UEJ, ETAIME QUAND ECRIS.",
}


def clear_mask(ref, ct):
    mask = [False] * len(ct)
    for sub, where in CLEAR.get(ref, []):
        if where == "start":
            assert ct.startswith(sub), (ref, sub)
            a = 0
        else:
            assert ct.endswith(sub), (ref, sub)
            a = len(ct) - len(sub)
        for k in range(a, a + len(sub)):
            mask[k] = True
    return mask


def symbols(ref, ct):
    """[(index in ct, raw char, key symbol or None)] for every enciphered char."""
    mask = clear_mask(ref, ct)
    out = []
    for i, ch in enumerate(ct):
        if mask[i] or not ch.isalnum():
            continue
        s = ch.lower()
        s = PRINTER.get(s, s)
        out.append((i, ch, s if s in DEC else None))
    return out


def align(ref, ct, claim):
    """Compare ct and claim token by token. Returns (problems, claimed letter per symbol index)."""
    mask = clear_mask(ref, ct)
    problems, letters = [], {}
    ct_toks, cl_toks = ct.split(), claim.split()
    # rebuild token start offsets in ct
    offs, pos = [], 0
    for t in ct_toks:
        pos = ct.index(t, pos)
        offs.append(pos)
        pos += len(t)
    if len(ct_toks) != len(cl_toks):
        problems.append(f"token count {len(ct_toks)} vs {len(cl_toks)}")
    for k, (t, c) in enumerate(zip(ct_toks, cl_toks)):
        if len(t) != len(c):
            problems.append(f"token {k}: length {t!r} vs {c!r}")
            continue
        for j, (a, b) in enumerate(zip(t, c)):
            gi = offs[k] + j
            if mask[gi] or not a.isalnum():
                if a != b:
                    problems.append(f"token {k}: clear/punct char {a!r} vs {b!r}")
                continue
            s = PRINTER.get(a.lower(), a.lower())
            letters[gi] = b
            if b == "?":
                continue
            if s not in DEC:
                problems.append(f"token {k} {t!r}: symbol {a!r} not in key but read {b!r}")
            elif b not in DEC[s]:
                problems.append(f"token {k} {t!r}: symbol {a!r} ({DEC[s]}) read {b!r}")
    return problems, letters


def viterbi(opts, scores, n=5):
    """Exact best path over per-position letter options under the 5-gram table (state = last n-1 letters)."""
    beams = {"": 0}
    back = []
    for o in opts:
        nb, bk = {}, {}
        for st, sc in beams.items():
            for L in o:
                s2 = st + L
                add = 0
                if len(s2) >= n:
                    idx = 0
                    for ch in s2[-n:]:
                        idx = idx * 26 + (ord(ch) - 65)
                    add = scores[idx]
                key = s2[-(n - 1):]
                v = sc + add
                if key not in nb or v > nb[key]:
                    nb[key], bk[key] = v, (st, L)
        beams = nb
        back.append(bk)
    st = max(beams, key=beams.get)
    out = []
    for bk in reversed(back):
        prev, L = bk[st]
        out.append(L)
        st = prev
    return "".join(reversed(out))


def main():
    import figlib as F
    scores = F.model("french").scores
    corpus = {a["ref"]: a for a in json.load(open(r"C:\Users\daniel.navarro\Documents\Figaro_work\corpus.json",
                                                    encoding="utf-8"))}
    totals = {}
    for ref, claim in CLAIM.items():
        ct = corpus[ref]["ct"]
        syms = symbols(ref, ct)
        problems, letters = align(ref, ct, claim)
        unknown = [(ch) for i, ch, s in syms if s is None]
        printer = [(i, ch) for i, ch, s in syms if ch.lower() in PRINTER]
        # independent choice: options per symbol; unknown symbols and claimed '?' get all letters of the
        # alphabet excluded (we use the claimed '?' -> 'X' filler is wrong); use E as neutral filler.
        opts = [DEC[s] if s else "E" for i, ch, s in syms]
        best = viterbi(opts, scores)
        claimed = "".join(letters.get(i, "#") for i, ch, s in syms)
        amb = sum(1 for i, ch, s in syms if s and len(DEC[s]) == 2)
        diffs = []
        for (i, ch, s), b, c in zip(syms, best, claimed):
            if s and len(DEC[s]) == 2 and c != "?" and b != c:
                diffs.append(f"{ch}@{i}: claim {c} / viterbi {b}")
        for (i, ch, s), c in zip(syms, claimed):
            if s:
                totals.setdefault(s, {}).setdefault(c, 0)
                totals[s][c] += 1
        print(f"=== {ref}  symbols={len(syms)}  two-letter symbols={amb}  unknown={unknown}  printer={printer}")
        print("  ct     :", ct)
        print("  claim  :", claim)
        print("  letters:", claimed)
        print("  viterbi:", best)
        print("  ALIGN  :", "OK" if not problems else problems)
        print("  diffs  :", diffs if diffs else "none")
    print("\nUse counts of claimed letters per symbol:")
    for s in "1234567890ndj":
        print(" ", s, totals.get(s))


if __name__ == "__main__":
    main()
