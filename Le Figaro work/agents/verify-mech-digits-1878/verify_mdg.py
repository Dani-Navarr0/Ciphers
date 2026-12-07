"""Independent mechanical verifier for the claimed M. D. G. family key (Le Figaro 1878-1879).

Reads the ciphertext from corpus.json (not from the solver's files), extracts the
enciphered digit part, joins all digits, splits before every nonzero digit, maps.
Written from the key_spec only; does not import the solver's script.
"""
import json
import sys

CORPUS = r"C:\Users\daniel.navarro\Documents\Figaro_work\corpus.json"

KEY = {
    "1": "R", "2": "O", "3": "S", "4": "I", "5": "T", "6": "A", "7": "U", "8": "L", "9": "N",
    "10": "E", "30": "D", "40": "M", "50": "V", "60": "C", "70": "F", "80": "H", "90": "P",
}


def tokens(digit_text):
    """Split a digit string before every nonzero digit (manual loop, no regex)."""
    digits = [ch for ch in digit_text if ch.isdigit()]
    out = []
    for ch in digits:
        if ch != "0":
            out.append(ch)
        else:
            if not out:
                out.append("0")  # only happens when a printed group starts with 0
            else:
                out[-1] += ch
    return out


def decode(digit_text):
    toks = tokens(digit_text)
    letters = []
    for t in toks:
        letters.append(KEY.get(t, "<" + t + "?>"))
    return toks, "".join(letters)


def enciphered_runs(ct):
    """Return maximal runs of the ad consisting only of digits, spaces, '-', '.'
    that contain at least one digit (the enciphered part)."""
    runs = []
    cur = ""
    for ch in ct:
        if ch.isdigit() or ch in " -.:":
            cur += ch
        else:
            if any(c.isdigit() for c in cur):
                runs.append(cur.strip(" .-:"))
            cur = ""
    if any(c.isdigit() for c in cur):
        runs.append(cur.strip(" .-:"))
    return runs


CLAIMS = {
    "18780608-GPM": "ET FAISMIMI",
    "18780707-GDMP": "PLANDULOUVRE",
    "18780928-MDG": "TUELLE DECEPTION MA ROSE AIMEE",
    "18781109-MDG": "MERCI PETITE ROSE CHERIE NAVRE DE TE SAVOIR MLADE NESPERE PLUS TE VOIR ICI",
    "18790510-GDM": "NAVREE MTARTUESURSANEASMIRNE TECRIS POSTE RESTANTE AIME MOI ET NE DESESPERE",
}

if __name__ == "__main__":
    corpus = json.load(open(CORPUS, encoding="utf-8"))
    by_ref = {d["ref"]: d for d in corpus}
    for ref, claim in CLAIMS.items():
        ct = by_ref[ref]["ct"]
        runs = enciphered_runs(ct)
        print("==", ref)
        print("   ct  :", ct.encode("ascii", "replace").decode())
        print("   runs:", runs)
        allrun = " ".join(runs)
        toks, plain = decode(allrun)
        print("   toks:", " ".join(toks))
        print("   mine:", plain)
        c = claim.replace(" ", "")
        print("   claim:", c)
        print("   MATCH" if plain == c else "   DIFF")
        # per-printed-group decode, to show where symbols straddle spaces
        groups = allrun.replace("-", " ").split()
        print("   groups:", [(g, decode(g)[1]) for g in groups])
        # variant with the claimed transcription fix
        if ref == "18790510-GDM":
            fixed = allrun.replace("30 108 103 90", "30 103 103 90")
            ftoks, fplain = decode(fixed)
            print("   fixed:", fplain)
            print("   MATCH (with fix)" if fplain == c else "   DIFF (with fix)")
