import string, sys
sys.stdout.reconfigure(encoding="utf-8")
AZ = string.ascii_uppercase
def dec(s, key): return " ".join("".join(key.get(c, c) for c in w) for w in s.split(" "))

# One writer
ONE = dict(zip("7 1 3 4 6 2 a m 5 n d 0 8 c r b s e t f p j h l g k".split(), AZ))
V1881 = dict(ONE); V1881.update({"9": "O", "l": "O", "i": "U", "G": "Y", "O": "L"})
print(dec("46cf5tf 2e547G f6c 08j6 Gli 467e0G 0m.ff06 h526 t78645 tl 27e.", V1881))
print(dec("O9i5t. b6ct75 f6 m75e 6c e6j6 f75n6 6c39e.", V1881), "znoxu.")
print(dec("8r je 35 10 6tf 87 tl 87 mod s.sw sp6 n74re6.", ONE))

# Louis
LOUIS = {"o": "A", "q": "Z", "b": "X"}
LOUIS.update(zip("9876543210", "BCDEFGHIJK")); LOUIS.update(zip("mlkjihgfedc", "LMNOPQRSTUV"))
print(dec("16eo2l 6lodc6e676f2g6og76ll6ke6ee6c6db68g2f.", LOUIS))

# Simple keys
K4 = dict(zip("02345678", "NUOIEAMR"))
K4.update({c.lower(): AZ[i - 1] for i, c in enumerate(AZ)}); K4.update({c: AZ[i - 1] for i, c in enumerate(AZ)})
print(dec("t675e4 6 m'i5285 r 25 u2 5d8486t e5w6ou n5", K4), "10", dec("e2 c32m5w68e e5t 40w6m4e5t 50 w34u285 g587.55. U30 h538h5t.", K4))
K2K = dict(zip("35247", "AEIOU"))
print(dec("K2K: q72n3s g3n3s t2nch D d5v4r3rt5... h333m! K f57? EEer27 3mb42s5 2 X.", K2K).upper())
RAB = dict(zip("12345789", "AEIOUMNR"))
print("Rab", dec("c48f318c2 1372 t45j459s.", RAB).upper())
IT = dict(zip("8 0 o 7 2 4 1 6 3 5 b c g d e f h x".split(), "ABBCDEFGILMNOPRSTU"))
print("83.", dec("78d3hg. o4c4. b38. 82ge8h8. 5x738. 7gbde8. f4bde4. 1368eg. f808hg.4. b8eh423. h3. b8c2g. xc. 0873g. h.", IT))
