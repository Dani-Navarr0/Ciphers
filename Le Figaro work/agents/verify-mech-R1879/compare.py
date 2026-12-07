# Token-by-token comparison of my decoder output with the claimed raw decryptions.
import json, re, collections
from verify import decode_ad, CORPUS

CLAIMS = {
    "18790130": "JE MANGE TES LEVRES Cherbourg R.",
    "18790213": "11 22 44 66 55 88 ECRIS LILLE R.",
    "18790304": "SERAI MARDI ANGERS ECRIRAI POSTE. — R.",
    "18790311a": "JEUDI ST BRIEUC ET RENNES R.",
    "18790313": "ALRIVE VENDREDI SOIR SI NOUVEAU ECRIS BUFFET GARE MOULINS R.",
    "18790320": "VAIS A NANTES MOMENT TROP BREF PRES TOI MILLE BAISERS A JEUDI. R.",
    "18790328": "ECRAI JEUDI VAIS A Tours R.",
    "18790406": "SERAI MARDI MIDI VIENS POTERNE SIX HEURES ECRIS BOURGES. R.",
    "18790424": "MES REGRETS DE MON SILENCE ECRIS LILLE MILLE BAISERS FIGARO JEUDI R.",
    "18790502": "DONNES NOUVELLES TE BIGE FORT ET SOUVENT A JEUDI. — R.",
    "18790516": "UNE SEULE LETTRE RECUE VIENDRAI FIN JUIN ECRIS LILLE Lille R.",
    "18790625": "VIEN LUNDI RUE ANDRE 1 EURE R.",
    "18790727": "1000 BAISERS JE FETE MARTHE AIMEE R.",
    "18790812-SigneR": "ECRIS NANTES ECRIRAI BIENTOT. — R.",
    "18790829-SigneR": "DONNE SANTE Caen INQIET BAISER R.",
    "18791005-SigneR": "MARDI TROIS HEURES RUE ANDRE. — R.",
    "18790123-11": "11. 22. 44. 66. 55. 88. 99. 77.00. 222. 444. RECLAMES. 444. Caen. R.",
    "18790227-9": "ECRBI PAS LIS TOUS LES JOURS FIGARO SERAI SAMEDI Le Mans R.",
    "18790306": "VEEBDRDI SAMEDI NANTES RECLAMES LETRE ECRIRAI POUR SAMEDI MATIN TE BIGES R.",
}


def norm(s):
    s = s.replace("�", "—").replace("—", " — ")
    return [t for t in re.split(r"\s+", s) if t]


corpus = {a["ref"]: a for a in json.load(open(CORPUS, encoding="utf-8"))}
codes_used = collections.Counter()
nsym = 0
for ref, claim in CLAIMS.items():
    mine, info = decode_ad(ref, corpus[ref]["ct"])
    a, b = norm(mine), norm(claim)
    diffs = [(i, x, y) for i, (x, y) in enumerate(zip(a, b)) if x != y]
    status = "MATCH" if not diffs and len(a) == len(b) else f"DIFF {diffs} len {len(a)}/{len(b)}"
    print(f"{ref:18} {status}")
    for core, w, codes, probs in info:
        for c in codes.split("-"):
            codes_used[c] += 1
            nsym += 1
print("enciphered symbols (letters decoded, incl. clear h/x inside code words):", nsym)
print("distinct codes:", len(codes_used), sorted(codes_used.items(), key=lambda kv: (len(kv[0]), kv[0])))
print("without h/x:", nsym - codes_used["h"] - codes_used["x"], "distinct", len([c for c in codes_used if c.isdigit()]))
print("digits in code words:", sum(len(core) for ref in CLAIMS for core, *_ in decode_ad(ref, corpus[ref]["ct"])[1]))
