import sys, re
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

KEY = {"3": "A", "s": "B", "h": "C", "p": "D", "m": "E", "4": "F", "b": "G", "r": "H", "7": "I", "u": "J",
       "2": "L", "y": "M", "g": "N", "t": "O", "8": "P", "a": "Q", "6": "R", "0": "S", "o": "S", "9": "T",
       "d": "U", "5": "V", "q": "X", "n": "Z", "i": "OU", "1": "EU"}
TARGET = ["18791021-LC15", "18801010-LC15"]
corp = {a["ref"]: a for a in F.corpus()}


def body(ct):
    ct = re.sub(r"^\s*L\.?\s*[CG]\.?\s*15\.\s*(—\s*)?", "", ct)
    ct = re.sub(r"^[^—]{0,25}—\s*", "", ct) if "—" in ct[:30] else ct
    return re.sub(r"[^A-Za-z0-9]", "", ct)


def dec(s):
    return "".join(KEY.get(c.lower(), "?") for c in s)
