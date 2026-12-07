"""Find substrings of the new ads that are isomorphic (same letter-repeat pattern, strict:
distinct letters map to distinct symbols) to the writer's old vocabulary."""
BODIES = {
    "A1": "rianvmgitmrv4w3trtiuik;ao",
    "A2": "tigik?etmrec2peivghwia;ac9vo",
    "A3": "ontpn;zsq8eear9e25dw2?6ndtmeeivao",
    "A4": "unpnz;tnzgitrianv?antdeivead4tao",
    "A5": "w2o7l4t9b8eiv9otw4pasdde7btnte9vo",
    "A6": "5uadliutdtync8wyremdwytwia6ivste3w3t",
}
import sys
strip = "strip" in sys.argv
if strip:
    BODIES = {k: v.replace(";", "").replace("?", "") for k, v in BODIES.items()}


def pat(s):
    m = {}
    return tuple(m.setdefault(c, len(m)) for c in s)


WORDS = """RECLET RECULETTRE TADVBMB TADMB VBMB TAD TADORE TOUJ TOUJOURS LUND LUNDI PARIS ADORE ADOR AMIADOR
MERCLET MERCI LETTRE LETT ECRIVEZ ECRIV TRISTE VAISBIEN MILBAIS MILLEBAISERS BAISERS SOUFF DESOL
REVPAR RENTR PENSQTOI TADFOL TATTIMPAT IMPAT TOUJSOUFF VOUSAD SANSVOUS PLUSAIMEE AIMEE TADTOUJ
MBBTEND TENDRES BIENMALH MALHEUREUX ECRIRE PASECR CRAIGNPAS ATTENDS ATTEND RECLETT""".split()
for w in WORDS:
    p = pat(w)
    n = len(w)
    for k, s in BODIES.items():
        for i in range(len(s) - n + 1):
            if pat(s[i:i + n]) == p:
                print(f"{w:12s} {k} @{i:2d} {s[i:i + n]}")
