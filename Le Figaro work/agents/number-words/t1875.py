import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\number-words")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
from shifts import ADS, words
T = {0:"R",1:"E",2:"M",3:"U",4:"A",5:"S",7:"I",8:"T",9:"N",11:"P",13:"V",17:"Q",20:"C",24:"D",57:"L",6:"O"}
for ref in ["18761114-DEFG","18770412-OPQ","18771006-OPQ","18771009-OPQ","18790819-CHARLES","18821010-LINETTE","19000625-2","19000715","18800807-7","18930317-EG"]:
    ws = words(ref)
    print("==", ref)
    for d in range(-12, 13):
        out = " ".join("".join(T.get(n + d, "?").lower() if (n+d) not in T else T[n+d] for n in w) for w in ws)
        known = sum(c != "?" for c in out if c != " ")
        tot = sum(len(w) for w in ws)
        if known >= 0.75 * tot:
            print(f"  d={d:+d} {out}")
