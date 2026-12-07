"""Exhaustive fill of the unread cipher letters (e, r, y in 1877; e in 1880) with the French 5-gram score.
Only a plausibility check of the unread passages; the key itself is not changed."""
import sys, itertools, string
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

base = dict(pair.split("=") for pair in "a=R b=U c=S d=Y f=V g=T h=H i=I l=N m=O n=L o=M s=A t=C u=B v=E".split())
ct77 = "umllvclmbfvnnvcfmdsxvsfvtbevcrygfvlsyckmagbxsn"
ct80 = "cmbhsigevgsombacvgvoinvusicvacgsrmav"
k77 = dict(base, k="P", x="G")
k80 = dict(base, r="D")

res = []
for e, r, y in itertools.product(string.ascii_uppercase, repeat=3):
    k = dict(k77, e=e, r=r, y=y)
    p = "".join(k[c] for c in ct77)
    res.append((F.score(p, "french"), e, r, y, p))
res.sort(reverse=True)
print("1877 top 25 fills (e, r, y):")
for s, e, r, y, p in res[:25]:
    print("  %.2f e=%s r=%s y=%s %s" % (s, e, r, y, p))
print("1877 with r=D (as 1879/1880), top 10:")
for s, e, r, y, p in [t for t in res if t[2] == "D"][:10]:
    print("  %.2f e=%s y=%s %s" % (s, e, y, p))

res = []
for e in string.ascii_uppercase:
    k = dict(k80, e=e)
    p = "".join(k[c] for c in ct80)
    res.append((F.score(p, "french"), e, p))
res.sort(reverse=True)
print("1880 fills of e:")
for s, e, p in res[:8]:
    print("  %.2f e=%s %s" % (s, e, p))
