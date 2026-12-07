"""L. C. 15 family key (1879-1881), applied mechanically to 18791021-LC15 and 18801010-LC15.
Every cipher symbol maps to one plaintext unit; words are run together, no spaces."""
KEY = {"3": "A", "s": "B", "h": "C", "p": "D", "m": "E", "4": "F", "b": "G", "r": "H", "7": "I", "u": "J",
       "2": "L", "y": "M", "g": "N", "t": "O", "8": "P", "a": "Q", "6": "R", "0": "S", "o": "S", "9": "T",
       "d": "U", "5": "V", "q": "X", "n": "Z", "i": "OU", "1": "EU"}
ADS = {
    "18791021-LC15": "Ym6hhrm63pt6adstgr6m54y6m5mgy72s",
    "18801010-LC15": "6m58365ssy32ro5ioyss9mgp93p9iu",
}
for ref, ct in ADS.items():
    pt = "".join(KEY[c] for c in ct.lower())
    print(ref, ct, "->", pt)
