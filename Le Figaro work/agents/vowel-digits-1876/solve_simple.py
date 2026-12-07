"""Simple keys found in the vowel-digits-1876 cluster: each enciphered token is read symbol by symbol;
a symbol in the key table is replaced, every other letter is kept as it is (it is in clear)."""

# 18780201-VESPER: digits 1-9 = the letters of the keyword LANDRECIES (Landrecies, Nord) without repeats.
VESPER = dict(zip("123456789", "LANDRECIS"))
# 18780223-KY: digits stand for vowels and for M, D; every other letter is in clear. 5 = U is a guess.
KY = {"0": "D", "2": "I", "3": "O", "4": "A", "5": "U", "6": "E", "8": "M"}


def read(token, key):
    return "".join(key.get(c, c.upper()) for c in token)


if __name__ == "__main__":
    print("VESPER:", read("56v8639469u8t6769t12f83", VESPER))
    print("KY:", " ".join(read(t, KY) for t in "4835 s48602 p4l r3y g4l v2tr".split()))
