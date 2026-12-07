import sys, re, json
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

ALL = ["18790809-LC15", "18790917-LC15", "18790924-LC15", "18791007-LC15", "18791015-LC15", "18791021-LC15",
       "18800828-LC15", "18800905-LC15", "18800912-LC15", "18800919-LC15", "18800926-LC15", "18801003-LC15",
       "18801010-LC15", "18801019-LC15", "18801026-LC15", "18810424-LC15", "18810816-LC15", "18810830-LC15",
       "18810918-LC15", "18810928-LC15", "18811018-LC15", "18820702-LC15"]


def body(ct):
    return re.sub(r"^.*?15\.\s*(—\s*)?", "", ct)


def apply(key, text):
    out = []
    for ch in text:
        c = ch.lower()
        if c in key:
            out.append(key[c])
        elif c.isalnum():
            out.append("_" if c.isalpha() else "#")
        else:
            out.append(ch)
    return "".join(out)


if __name__ == "__main__":
    key = dict(kv.split("=") for kv in sys.argv[1].split(","))
    refs = sys.argv[2].split(",") if len(sys.argv) > 2 else ALL
    for a in F.ads(refs):
        b = body(a["ct"])
        print(a["ref"], b)
        print(" " * len(a["ref"]), apply(key, b))
