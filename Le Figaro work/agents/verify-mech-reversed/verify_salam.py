"""Independent mechanical check of the SALAM 1878 word-reversal claim.
Own implementation: tokenises each ciphertext into word tokens and separators, reverses the tokens
named in the key_spec (multi-token span 'ytis orbénet' handled as one joined word), upper-cases them,
rebuilds the ad and compares token-by-token with the claimed raw_decryption.
Also reverses every OTHER word token, to show which clear tokens would (not) give words backwards.
"""
import json
import re
import sys
import unicodedata

CORPUS = r"C:\Users\daniel.navarro\Documents\Figaro_work\corpus.json"

# enciphered tokens as specified in the key_spec, by ad (multi-word span given as tuple)
ENC = {
    "18780525-SALAM": ["Reih", "el", "noyar", "ecnecsba", ("ytis", "orbénet")],
    "18780611-SALAM": ["Xuey"],
    "18780628-SALAM": ["tse'c", "etted", "elioté'd"],
}

CLAIMED = {
    "18780525-SALAM": "SALAM! HIER LE! RAYON-to-day, ABSCENCE! TENÉBROSITY-whe-ar-70? answ. immedly I will news frequently.",
    "18780611-SALAM": "SALAM. YEUX d. cœ. s. l. mei. q. émot reibe. cherc. cerb. mal!",
    "18780628-SALAM": "SALAM! taf. ch. J. d. t. croire! C'EST u. DETTE! D'ÉTOILE",
}

TOK = re.compile(r"([^\s\-!?,.]+)")


def tokens(s):
    """split into alternating [sep, word, sep, word, ..., sep]"""
    return TOK.split(s)


def rev(w):
    return w[::-1].upper()


def decode(ct, enc):
    parts = tokens(ct)
    words_idx = [i for i in range(1, len(parts), 2)]
    queue = list(enc)
    out = list(parts)
    k = 0
    used = []
    while k < len(words_idx) and queue:
        i = words_idx[k]
        item = queue[0]
        if isinstance(item, tuple):
            # multi-word span: consecutive word tokens separated by a single space
            n = len(item)
            idxs = words_idx[k:k + n]
            if [parts[j] for j in idxs] == list(item) and all(parts[j + 1] == " " for j in idxs[:-1]):
                joined = "".join(item)
                out[idxs[0]] = rev(joined)
                for j in idxs[1:]:
                    out[j] = ""
                    out[j - 1] = ""      # drop the inner space
                used.append((" ".join(item), rev(joined)))
                queue.pop(0)
                k += n
                continue
        elif parts[i] == item:
            out[i] = rev(item)
            used.append((item, rev(item)))
            queue.pop(0)
        k += 1
    if queue:
        raise ValueError("spans not found: %r" % queue)
    return "".join(out), used


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    corpus = {r["ref"]: r for r in json.load(open(CORPUS, encoding="utf-8"))}
    for ref, enc in ENC.items():
        ct = corpus[ref]["ct"]
        print("=" * 70)
        print(ref)
        print("ct      :", ct)
        # codepoint check for apostrophes / accents
        odd = sorted({(c, "U+%04X" % ord(c), unicodedata.name(c, "?")) for c in ct if ord(c) > 127 or c == "'"})
        print("non-ascii/apostrophe chars:", odd)
        dec, used = decode(ct, enc)
        for a, b in used:
            print("   %-15s -> %s" % (a, b))
        cl = CLAIMED[ref]
        print("mine    :", dec)
        print("claimed :", cl)
        print("IDENTICAL" if dec == cl else "DIFFERENT")
        if dec != cl:
            a, b = tokens(dec), tokens(cl)
            for x, y in zip(a, b):
                if x != y:
                    print("   diff:", repr(x), repr(y))
        # reverse every other word token (diagnostic)
        parts = tokens(ct)
        enc_flat = set()
        for e in enc:
            enc_flat.update(e if isinstance(e, tuple) else [e])
        others = [parts[i] for i in range(1, len(parts), 2) if parts[i] not in enc_flat]
        print("other tokens reversed:", [(w, w[::-1]) for w in others])


if __name__ == "__main__":
    main()
