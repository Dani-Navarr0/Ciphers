"""Independent mechanical check of the Jane family claim (written from scratch, not from the solver).

Loads the ciphertext from corpus.json, applies the key as stated in key_spec, and compares with
the claimed raw_decryption token by token (letters only, word breaks ignored and then compared
separately).
"""
import json
import re
import sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")
CORPUS = r"C:\Users\daniel.navarro\Documents\Figaro_work\corpus.json"


def n2l(n):
    # key_spec: 1-24 -> ABCDEFGHIJKLMNOPQRSTUVWXYZ[n] (A=0); 25 -> A; 30-39 A; 40-49 E; 50-59 I; 60-69 O; 70-79 U
    if 1 <= n <= 24:
        return chr(ord("A") + n)
    if n == 25 or 30 <= n <= 39:
        return "A"
    if 40 <= n <= 49:
        return "E"
    if 50 <= n <= 59:
        return "I"
    if 60 <= n <= 69:
        return "O"
    if 70 <= n <= 79:
        return "U"
    return "?" + str(n) + "?"


CLAIMED = {
    "18860906-Jane": "JE T AIME ET VIS DANS — TA PENSE MON COEUR SAIGNE ET SOUF RE DE NOTRE SEPAR ATION A "
                     "PERPETUITE GUERIS TOI SERA CONSOLATIN A 1925. — Jane.",
    "18860908-Jane": "LE FORMAT DE CE JOURN AL N E PEUT SUF I-RE A ENVELOP ER LES EPANS DE MON COEUR LES "
                     "BAISERS LES CARES ESTOUS LES SENTIMENTS DE MON AMOUR QUE J ENVOIE HOTEL DE GENEVE AMA. — Jane.",
}

ads = {a["ref"]: a for a in json.load(open(CORPUS, encoding="utf-8")) if a["ref"] in CLAIMED}
allnums = []
for ref in sorted(ads):
    ct = ads[ref]["ct"]
    print("=" * 100)
    print(ref)
    print("CT repr tail:", repr(ct[-20:]))
    # strip clear signature (last em-dash or the U+FFFD stand-in)
    body = re.split(r"[\u2014\ufffd]\s*Jane\.\s*$", ct)[0]
    # Variant A: corpus transcription literally (every maximal digit run = one number)
    # Variant B: drop-cap fix applied for 18860908 ('1 1.46.' -> '11.46.')
    variants = {"literal": body}
    if ref == "18860908-Jane":
        assert body.startswith("1 1.46.")
        variants["dropcap-fix"] = "11.46." + body[len("1 1.46."):]
    for vname, b in variants.items():
        # word segmentation by the claimed separators
        if ref == "18860906-Jane":
            wsep = r"\s+-\s+|\s*[\u2014\ufffd|]\s*|\.\s+-\s+"
        else:
            wsep = r"\s+"
        words = [w for w in re.split(wsep, b) if w.strip()]
        out_words = []
        nums_here = []
        for w in words:
            nums = re.findall(r"\d+", w)
            if len(nums) == 1 and nums[0] == "1925":
                out_words.append("1925.")
                continue
            nums_here += [int(x) for x in nums]
            # keep internal hyphen visible (e.g. '8-17.4')
            parts = re.split(r"(-)", w)
            s = ""
            for p in parts:
                if p == "-":
                    s += "-"
                else:
                    s += "".join(n2l(int(x)) for x in re.findall(r"\d+", p))
            out_words.append(s)
        mine = " ".join(out_words)
        print(f"[{vname}] numbers={len(nums_here)}")
        print("  MINE   :", mine)
        if vname != "literal" or ref == "18860906-Jane":
            allnums += nums_here
            claim = CLAIMED[ref]
            claim_body = re.split(r"\s*—\s*Jane\.\s*$", claim)[0]
            print("  CLAIM  :", claim_body)
            ml = re.sub(r"[^A-Z]", "", mine)
            cl = re.sub(r"[^A-Z]", "", claim_body)
            print("  letters equal:", ml == cl, len(ml), len(cl))
            if ml != cl:
                for i, (x, y) in enumerate(zip(ml, cl)):
                    if x != y:
                        print("   first diff at", i, ml[max(0, i - 10):i + 10], "|", cl[max(0, i - 10):i + 10])
                        break
            # token-by-token comparison (word breaks)
            mt = [re.sub(r"[^A-Z0-9-]", "", t) for t in mine.split()]
            ctk = [re.sub(r"[^A-Z0-9-]", "", t) for t in claim_body.split()]
            ctk = [t for t in ctk if t]
            print("  tokens mine/claim:", len(mt), len(ctk), "identical:", mt == ctk)
            if mt != ctk:
                import difflib
                for op in difflib.SequenceMatcher(None, mt, ctk).get_opcodes():
                    if op[0] != "equal":
                        print("   ", op[0], mt[op[1]:op[2]], ctk[op[3]:op[4]])

print("=" * 100)
cnt = Counter(allnums)
print("total enciphered numbers (06 literal + 08 dropcap-fix):", len(allnums), "distinct:", len(cnt))
print("outside rule:", [n for n in cnt if n2l(n).startswith("?")])
by = {}
for n, k in sorted(cnt.items()):
    by.setdefault(n2l(n), []).append(f"{n}x{k}" if k > 1 else str(n))
for L in sorted(by):
    print(" ", L, ":", ", ".join(by[L]))
used = set(cnt)
print("unused 0-79:", [n for n in range(0, 80) if n not in used])
