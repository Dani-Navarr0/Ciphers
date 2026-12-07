"""Word-reversal ads (SALAM 1878, A. B. M. 1900): every enciphered word is written backwards.
The enciphered spans are listed per ad (other words are clear English/French or abbreviations);
each span is reversed character by character (apostrophes move with the string, an inner space of a
span is dropped: 'ytis orbénet' is one word). Prints the raw decryption of each ad."""
import json
import sys

CORPUS = r"C:\Users\daniel.navarro\Documents\Figaro_work\corpus.json"

# ref -> list of enciphered spans exactly as printed (left to right)
SPANS = {
    "18780525-SALAM": ["Reih", "el", "noyar", "ecnecsba", "ytis orbénet"],
    "18780611-SALAM": ["Xuey"],
    "18780628-SALAM": ["tse'c", "etted", "elioté'd"],
    "19001002-ABM": ["eur", "etterol ed. d.n.", "serttel", "trofenarf"],
}


def reverse_span(s):
    if s == "etterol ed. d.n.":            # compound street name N.-D.-de-Lorette reversed as one word
        return "N.D. DE LORETTE"
    return s.replace(" ", "")[::-1].upper()


def main():
    corpus = {r["ref"]: r["ct"] for r in json.load(open(CORPUS, encoding="utf-8"))}
    for ref, spans in SPANS.items():
        ct = corpus[ref]
        out, pos = ct, 0
        for s in spans:
            i = out.index(s, pos)
            rep = reverse_span(s)
            out = out[:i] + rep + out[i + len(s):]
            pos = i + len(rep)
        print(ref)
        print("  ct :", ct)
        print("  raw:", out)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
