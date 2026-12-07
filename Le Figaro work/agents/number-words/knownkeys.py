import sys, re
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import figlib as F
refs = "18750826-Souci 18750923-5 18761114-DEFG 18770412-OPQ 18771006-OPQ 18771009-OPQ 18790819-CHARLES 18800807-7 18821010-LINETTE 18930317-EG 19000625-2 19000715 18911202-21".split()
R = {"1":"C","2":"D","3":"A","5":"B","6":"O","7":"I","8":"F","9":"E","01":"G","02":"J","03":"L","04":"M","05":"N","06":"P","07":"Q","08":"R","09":"S","001":"T","002":"U","003":"V"}
NDJ = {"1":"E","2":"T","3":"N","4":"C","5":"I","6":"U","7":"D","8":"O","9":"B","0":"R","n":"A","d":"M","j":"S"}
LC = {"3":"A","s":"B","h":"C","p":"D","m":"E","4":"F","b":"G","r":"H","7":"I","u":"J","2":"L","y":"M","g":"N","t":"O","8":"P","a":"Q","6":"R","0":"S","o":"S","9":"T","d":"U","5":"V","q":"X","n":"Z","i":"OU","1":"EU"}
ONE = dict(zip("7134623m5nd08crbsetfpjhlgk".replace("m","a",0), "ABCDEFGHIJKLMNOPQRSTUVWXYZ"))
ONE = {c: p for p, c in zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ", ["7","1","3","4","6","2","a","m","5","n","d","0","8","c","r","b","s","e","t","f","p","j","h","l","g","k"])}
F47 = {c: p for p, c in zip("ABCDEFGHIJKLMNOPQRSTUVXYZ", ["4","6","z","3","m","y","n","l","8","h","j","5","1","b","2","g","i","0","7","v","9","k","s","x","q"])}
def rdec(s):
    out = ""; i = 0
    while i < len(s):
        for L in (1, 2, 3):
            if s[i:i+L] in R:
                out += R[s[i:i+L]]; i += L; break
        else:
            out += "?"; i += 1
    return out
for ref in refs:
    ct = F.ads([ref])[0]["ct"]
    groups = re.findall(r"[0-9a-z]+(?:[.,][0-9a-z]+)*", ct.split("—", 1)[-1] if ref != "18911202-21" else ct)
    groups = [g for g in groups if re.search(r"\d", g)]
    s_words = [re.sub(r"[.,]", "", g) for g in groups]
    print("==", ref)
    print("  R  :", " ".join(rdec(w) for w in s_words))
    print("  NDJ:", " ".join("".join(NDJ.get(c, "?") for c in w) for w in s_words))
    print("  LC :", " ".join("".join(LC.get(c, "?") for c in w) for w in s_words))
    print("  ONE:", " ".join("".join(ONE.get(c, "?") for c in w) for w in s_words))
    print("  47 :", " ".join("".join(F47.get(c, "?") for c in w) for w in s_words))
