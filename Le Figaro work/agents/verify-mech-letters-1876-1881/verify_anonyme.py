"""Independent verification of the claimed ANONYME (1881-07-01) decryption.
Own decoder; does not reuse solver scripts."""
import json, re, collections

CORPUS = r"C:\Users\daniel.navarro\Documents\Figaro_work\corpus.json"
REF = "18810701-ANONYME"

# Key as stated in key_spec (cipher -> plain)
KEY_SPEC = {"a": "S", "b": "P", "d": "I", "e": "N", "g": "T", "h": "R", "i": "O",
            "j": "U", "k": "V", "l": "E", "n": "C", "p": "M", "r": "A", "s": "L",
            "t": "D", "v": "G", "x": "J"}

# Key as stated in key_summary (plain = cipher); invert to cipher -> plain
SUMMARY = "A=r C=n D=t E=l G=v I=d J=x L=s M=p N=e O=i P=b R=h S=a T=g U=j V=k"
KEY_SUM = {}
for pair in SUMMARY.split():
    p, c = pair.split("=")
    assert c not in KEY_SUM, ("duplicate cipher letter", c)
    KEY_SUM[c] = p

# Key table markdown
TABLE_PLAIN = "A C D E G I J L M N O P R S T U V".split()
TABLE_CIPH = "r n t l v d x s p e i b h a g j k".split()
KEY_TAB = {c: p for p, c in zip(TABLE_PLAIN, TABLE_CIPH)}

print("key_spec == key_summary:", KEY_SPEC == KEY_SUM)
print("key_spec == key_table  :", KEY_SPEC == KEY_TAB)
print("plain letters distinct:", len(set(KEY_SPEC.values())) == len(KEY_SPEC))

corpus = json.load(open(CORPUS, encoding="utf-8"))
ad = [x for x in corpus if x["ref"] == REF][0]
ct = ad["ct"]
print("CT:", ct)

# Enciphered segment as claimed
enc_start = ct.index("El bjd")
enc_end = ct.index("rtdlj") + len("rtdlj")
enc = ct[enc_start:enc_end]
print("ENC:", enc)


def dec(s):
    out = []
    for ch in s:
        if ch.isalpha():
            out.append(KEY_SPEC.get(ch.lower(), "?"))
        else:
            out.append(ch)
    return "".join(out)


mine = dec(enc)
print("MINE:", mine)
raw_full = ct[:enc_start] + mine + ct[enc_end:]
print("MY RAW:", raw_full)

claimed_raw = ("ANONYME. — NE PUI LUTER AVEC VOU, PA REPONSES DEMANDE NECRI PLU, "
               "MENSONGE TOUJOUR ADIEU. — A. 30. 12. — Plusieurs lettres t'attendent à la poste.")
print("CLAIMED:", claimed_raw)

# token comparison of the enciphered portion
mt = re.findall(r"[A-Z?]+", mine)
ct_tokens = re.findall(r"[A-Za-z]+", enc)
claimed_enc = claimed_raw[claimed_raw.index("NE PUI"):claimed_raw.index("ADIEU") + 5]
cl = re.findall(r"[A-Z]+", claimed_enc)
print("n tokens mine/claimed:", len(mt), len(cl))
for a, b, c in zip(ct_tokens, mt, cl):
    print(f"  {a:10s} -> {b:10s} claimed {c:10s} {'OK' if b == c else 'DIFF'}")
print("Full raw identical:", raw_full == claimed_raw)

# statistics
letters = [c.lower() for c in enc if c.isalpha()]
cnt = collections.Counter(letters)
print("enciphered letters:", len(letters), "distinct:", len(cnt))
print("counts:", sorted(cnt.items(), key=lambda x: -x[1]))
unused = [c for c in "abcdefghijklmnopqrstuvwxyz" if c not in cnt]
print("cipher letters not occurring:", unused)

# Is there any rule? plain index vs cipher index
A = "abcdefghijklmnopqrstuvwxyz"
for c, p in sorted(KEY_SPEC.items(), key=lambda x: x[1]):
    print(f"  plain {p} ({A.index(p.lower()):2d}) <- cipher {c} ({A.index(c):2d})  diff {(A.index(c)-A.index(p.lower()))%26:2d}")
