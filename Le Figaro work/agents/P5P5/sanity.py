"""Check: does spsa_inj recover a random simple substitution of a French telegraphic text of ~170 symbols?"""
import random, subprocess, sys
pt = ("papa je pense a toi nuit et jour reviens vite je suis triste sans toi ecris moi poste restante "
      "lettre recue merci mille baisers ta petite femme qui taime toujours plus que tout")
syms = list("123456789abcdefgilnopsuvz")
random.seed(5)
letters = sorted(set(pt.replace(" ", "")))
random.shuffle(syms)
key = dict(zip(letters, syms))
ct = " ".join("".join(key[c] for c in w) for w in pt.split())
print(len(pt.replace(" ", "")), ct)
open("sanity_ct.txt", "w").write(ct)
