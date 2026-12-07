KEY = dict(zip("123456789", "AEIOUBCDF"))
KEY.update({"a": "R", "b": "S", "c": "T", "d": "V", "e": "P"})
def read(token):
    return "".join(KEY.get(c.lower() if c.isalpha() else c, c.upper()) for c in token)
AD1 = "L5n83 92n2c. M1a83 l3a2 9. C5 2 m1 d3 j2 613b2 c c2 7h1am."
AD2 = "613b2ab e1ac454. c45j45a m38m."
for ad in (AD1, AD2):
    print(" ".join(read(t.strip(".")) for t in ad.split()))
print(read("13a2"))
