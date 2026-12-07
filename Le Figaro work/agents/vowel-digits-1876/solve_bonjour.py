"""Bonjour family (18760206-bonjour, 18760213-bonjour): vowels A E I O U = 1 2 3 4 5, consonants B C D F = 6 7 8 9,
consonants R S T V = a b c d (case ignored), every other letter in clear. 'e' = P is read from one word only
(e1ac454 -> PARTOU?), so it is uncertain. The transcription '13a2' is read with the printer's 1 for l."""

KEY = dict(zip("123456789", "AEIOUBCDF"))
KEY.update({"a": "R", "b": "S", "c": "T", "d": "V", "e": "P"})


def read(token):
    return "".join(KEY.get(c.lower() if c.isalpha() else c, c.upper()) for c in token)


AD1 = "L5n83 92n2c. M1a83 l3a2 9. C5 2 m1 d3 j2 613b2 c c2 7h1am."   # '13a2' read 'l3a2', 'mi' read 'm1'
AD2 = "613b2ab e1ac454. c45j45a m38m."                                # 'elac454' read 'e1ac454'

if __name__ == "__main__":
    for ad in (AD1, AD2):
        print(" ".join(read(t.strip(".")) for t in ad.split()))
