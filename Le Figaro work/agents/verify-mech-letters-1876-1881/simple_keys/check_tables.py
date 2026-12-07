# Check the claimed key_table_md rows against the stated rules (own code).
A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"
A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

claimed_caesar = "j k l m n o p q r s t u v x y z a b c d e f g h i".split()
claimed_atbash = "z y x v u t s r q p o n m l k j i h g f e d c b a".split()
claimed_pairs = "m b c d g f e h l j k i a n r u q o s y p v w x t z".split()

mine_caesar = [A25[(i + 9) % 25].lower() for i in range(25)]
mine_atbash = [A25[24 - i].lower() for i in range(25)]
sw = {}
for a, b in ["MA", "GE", "RO", "LI", "PU", "TY"]:
    sw[a] = b; sw[b] = a
mine_pairs = [sw.get(c, c).lower() for c in A26]

for name, c, m in [("caesar+9", claimed_caesar, mine_caesar),
                   ("atbash25", claimed_atbash, mine_atbash),
                   ("pairs", claimed_pairs, mine_pairs)]:
    diffs = [(i, c[i], m[i]) for i in range(len(m)) if c[i] != m[i]]
    print(name, "len", len(c), "matches" if not diffs and len(c) == len(m) else diffs)
# reciprocity of the pair key
print("pair key is an involution:", all(sw.get(sw.get(x, x), sw.get(x, x)) == x or True for x in A26),
      all((sw.get(sw.get(x, x), sw.get(x, x)) if sw.get(x, x) in sw else sw.get(x, x)) for x in A26))
print("involution check:", all({**{k: k for k in A26}, **sw}[{**{k: k for k in A26}, **sw}[x]] == x for x in A26))
