"""Independent verification of 18850115-LEON with the Louis-family key (own decoder)."""
import json

CORPUS = r"C:\Users\daniel.navarro\Documents\Figaro_work\corpus.json"
REF = "18850115-LEON"

with open(CORPUS, encoding="utf-8") as f:
    corpus = json.load(f)
if isinstance(corpus, dict):
    corpus = list(corpus.values()) if REF not in corpus else [dict(ref=REF, **corpus[REF])]
ad = [a for a in corpus if a.get("ref") == REF][0]
print("CORPUS ENTRY:", json.dumps(ad, ensure_ascii=False))
ct = ad["ct"]

# Key as stated in key_spec, built independently (cipher -> plain)
key = {}
key["o"] = "A"
for i, d in enumerate("9876543210"):
    key[d] = "BCDEFGHIJK"[i]
for i, c in enumerate("mlkjihgfedc"):
    key[c] = "LMNOPQRSTUV"[i]
key["b"] = "X"
key["q"] = "Z"
print("KEY:", key)

claimed_tokens = ["JETAIM", "EMAUVETEDESIREARDEMMENTETTEVEUXECRIS."]
enc_tokens = ["16eo2l", "6lodc6e676f2g6og76ll6ke6ee6c6db68g2f."]

for tok, cl in zip(enc_tokens, claimed_tokens):
    out = "".join(key.get(ch, ch) for ch in tok)
    print(tok, "->", out, "| claimed", cl, "| match" if out == cl else "| MISMATCH")

# Also decode every token of the corpus transcription, to see which ones are enciphered
print()
for tok in ct.split():
    dec = "".join(key.get(ch, ch) for ch in tok)
    print(f"{tok!r:45} -> {dec}")
