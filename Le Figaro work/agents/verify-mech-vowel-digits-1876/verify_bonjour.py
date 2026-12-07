"""Independent verifier for the claimed 'Bonjour' family (18760206-bonjour, 18760213-bonjour).
(Named verify_bonjour.py because another verifier writes verify.py / cross.py in this same folder.)

Written from the key_spec only (solver scripts not used):
  1=A 2=E 3=I 4=O 5=U 6=B 7=C 8=D 9=F a=R b=S c=T d=V e=P ; case ignored; every other letter kept in clear.
Ciphertext is loaded from corpus.json. Enciphered tokens are chosen by hand from the ad (clear heading and clear
French words are kept). Transcription corrections are applied only in the 'with corrections' pass, so both the
as-transcribed and the corrected outputs are shown.
"""
import io
import json
import os
import re
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
CORPUS = os.path.join("C:\\", "Users", "daniel.navarro", "Documents", "Figaro_work", "corpus.json")

KEY = {"1": "A", "2": "E", "3": "I", "4": "O", "5": "U", "6": "B", "7": "C", "8": "D", "9": "F",
       "a": "R", "b": "S", "c": "T", "d": "V", "e": "P"}


def dec(token):
    out = []
    for ch in token:
        k = ch.lower()
        if k in KEY:
            out.append(KEY[k])
        elif ch.isalpha():
            out.append(ch.upper() + "*")   # '*' marks a letter that the key leaves in clear
        else:
            out.append(ch)
    return "".join(out)


ADS = {
    "18760206-bonjour": {
        "clear_first": 1,                      # 'Bonjour.' is clear; the rest is enciphered
        "fix": {"13a2": "l3a2", "mi": "m1"},
        "claim": "Bonjour. LUNDI FENET. MARDI LIRE(?) F. TU E MA VI JE BAISE T TE CHARM.",
    },
    "18760213-bonjour": {
        "enc": {"613b2ab", "elac454", "c45j45a", "m38m"},
        "fix": {"elac454": "e1ac454"},
        "claim": "BONJOUR. Ecr. vite à p. ami. BAISERS PARTOU?(?). Je t'a. TOUJOUR ?MIDM?.",
    },
}


def tokens(ct):
    # split on spaces and on '.' glued to the next token ('9.C5' -> '9.', 'C5')
    return re.sub(r"\.(?=\S)", ". ", ct).split()


def is_enc(spec, i, core):
    return i >= spec["clear_first"] if "clear_first" in spec else core in spec["enc"]


def main():
    corpus = {a["ref"]: a for a in json.load(open(CORPUS, encoding="utf-8"))}
    for ref, spec in ADS.items():
        ct = corpus[ref]["ct"]
        print("=" * 100)
        print(ref, "|", corpus[ref]["date"])
        print("CT               :", ct)
        toks = tokens(ct)
        for mode in ("as transcribed", "with corrections"):
            res = []
            for i, t in enumerate(toks):
                core = t.rstrip(".")
                tail = t[len(core):]
                if not is_enc(spec, i, core):
                    res.append(t)
                    continue
                if mode == "with corrections":
                    core = spec["fix"].get(core, core)
                res.append(dec(core) + tail)
            print(f"{mode:17s}:", " ".join(res))
        print("CLAIM            :", spec["claim"])
        claim_toks = [re.sub(r"\(\?\)", "", x).strip(".") for x in spec["claim"].split()]
        mine = []
        for i, t in enumerate(toks):
            core = t.rstrip(".")
            if is_enc(spec, i, core):
                mine.append(dec(spec["fix"].get(core, core)).replace("*", ""))
            else:
                mine.append(core)
        print("token comparison (mine with corrections | claim; punctuation and (?) removed):")
        for a, b in zip(mine, claim_toks):
            print(f"   {a:12s} | {b:12s}{'' if a == b else '   <-- differs'}")
        if len(mine) != len(claim_toks):
            print("   token count differs:", len(mine), len(claim_toks))

    print("=" * 100)
    print("symbol use over both ads (with corrections):")
    use = {}
    for ref, spec in ADS.items():
        for i, t in enumerate(tokens(corpus[ref]["ct"])):
            core = t.rstrip(".")
            if not is_enc(spec, i, core):
                continue
            core = spec["fix"].get(core, core)
            for ch in core:
                use.setdefault(ch.lower(), []).append(core)
    for s in sorted(use):
        print(f"   {s} -> {KEY.get(s, s.upper() + ' (clear)')}: {len(use[s])} uses in {sorted(set(use[s]))}")


if __name__ == "__main__":
    main()
