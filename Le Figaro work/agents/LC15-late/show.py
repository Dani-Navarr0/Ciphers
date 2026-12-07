"""Show the six ads under a partial key given on the command line, e.g.
python show.py t=T i=OU u=J k=R ;=S n=A p=M z=I
Known symbols print as UPPER plaintext, unknown symbols as lower-case cipher in brackets-free form."""
import sys
NEW = {
    "A1 18810816": "rianvmgitmrv4w3trtiuik;ao",
    "A2 18810830": "tigik?etmrec2peivghwia;ac9vo",
    "A3 18810918": "ontpn;zsq8eear9e25dw2?6ndtmeeivao",
    "A4 18810928": "unpnz;tnzgitrianv?antdeivead4tao",
    "A5 18811018": "w2o7l4t9b8eiv9otw4pasdde7btnte9vo",
    "A6 18820702": "5uadliutdtync8wyremdwytwia6ivste3w3t",
}


def parse(args):
    key = {}
    for a in args:
        c, p = a.split("=", 1)
        key[c] = p
    return key


def show(key):
    for k, t in NEW.items():
        top = ""
        bot = ""
        for c in t:
            p = key.get(c, "")
            w = max(len(p), 1)
            top += c.ljust(w)
            bot += (p if p else ".").ljust(w)
        print(f"{k}\n   {top}\n   {bot}")
    inv = {}
    for c, p in key.items():
        inv.setdefault(p, []).append(c)
    print("plain->cipher:", " ".join(f"{p}={'/'.join(v)}" for p, v in sorted(inv.items())))
    used = set("".join(NEW.values()))
    print("unassigned symbols:", " ".join(sorted(used - set(key))))


if __name__ == "__main__":
    show(parse(sys.argv[1:]))
