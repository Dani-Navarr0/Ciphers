"""Screen the whole corpus for other ads written in the NDJ polyphonic key."""
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\NDJ")
import poly
from common import F

KEY = poly.parse_key("1=EV,2=LT,3=NH,4=C,5=I,6=UF,7=DP,8=OJ,9=BQ,0=R,n=A,d=M,j=S")
OK = set("0123456789ndj")
for a in F.corpus():
    ct = a["ct"]
    al = [c for c in ct if c.isalnum()]
    if len(al) < 12:
        continue
    low = [c.lower() for c in al]
    frac = sum(c in OK for c in low) / len(low)
    digits = sum(c.isdigit() for c in low) / len(low)
    if frac < 0.75 or digits < 0.4:
        continue
    seq = [c for c in low if c in OK]
    p, s = poly.viterbi(seq, KEY)
    print(f"{s:6.1f} {frac:.2f} {a['ref']:14s} {ct[:90]}")
    print(f"{'':22s} {p[:90]}")
