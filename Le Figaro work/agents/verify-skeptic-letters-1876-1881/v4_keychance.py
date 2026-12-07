"""Skeptic check 4: chance that a random key shows a French word in the 6-run of consecutive cipher letters
g h i j k l (claimed: T R O U V E), with the CCT French word list (90k words, accents stripped), plain letters
drawn without replacement with French frequencies. Also: does SP?IN? have a filling other than SPHINX among
the plain letters absent from the reading (B F H K Q W X Y Z)?"""
import random, unicodedata

def strip(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")

words = {strip(w.strip()).upper() for w in open(r"C:\Users\daniel.navarro\Documents\Cipher-Cracker-Toolkit-CCT-\Dictionaries\french.txt", encoding="utf-8")}
words = {w for w in words if w.isalpha()}
w6 = {w for w in words if len(w) == 6 and len(set(w)) == 6}
w5 = {w for w in words if len(w) == 5 and len(set(w)) == 5}
print("6-letter distinct:", len(w6), " 5-letter distinct:", len(w5))
unused = set("BFHKQWXYZ")
print("SP?IN? fillings from unused letters:", [w for w in words if len(w) == 6 and w.startswith("SP") and w[3:5] == "IN" and w[2] in unused and w[5] in unused])
freq = dict(E=17.3, A=8.2, S=7.9, I=7.3, T=7.2, N=7.1, R=6.6, U=6.3, L=5.5, O=5.4, D=3.7, C=3.3, M=3.0, P=3.0,
            V=1.6, Q=1.4, G=1.0, F=1.1, B=0.9, H=0.7, J=0.5, X=0.4, Y=0.3, Z=0.1, K=0.05, W=0.05)
letters, weights = list(freq), list(freq.values())
for label, wts0 in (("French-weighted", weights), ("uniform", [1.0] * 26)):
    rng = random.Random(9)
    N = 400000
    h6 = h5 = 0
    for _ in range(N):
        pool = letters[:]; wts = wts0[:]
        seq = []
        for _ in range(6):
            c = rng.choices(range(len(pool)), weights=wts)[0]
            seq.append(pool.pop(c)); wts.pop(c)
        s = "".join(seq)
        h6 += s in w6
        h5 += (s[:5] in w5) or (s[1:] in w5)
    print("%s: P(6-run word) = %d/%d = %.1e ; P(5-run word) = %d/%d = %.1e" % (label, h6, N, h6 / N, h5, N, h5 / N))
