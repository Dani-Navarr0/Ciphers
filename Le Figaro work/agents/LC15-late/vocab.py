"""Coverage annealer: find a simple (injective) key under which the six late ads are covered as much as
possible by the writer's own vocabulary (tokens of the 14 solved L. C. 15 ads + a few love-telegram words).
Score = sum over covered letters (token length^1.3), DP over each ad; uncovered letters score 0.
usage: python vocab.py restarts iters [--digits] [--punct]"""
import sys, math, random, time
from tele import NEW

TOK = """REC RECU LET LETT LETTRE LETTRES TAD TADORE ADORE ADOR VB MB VBMB TOUJ TOUJOURS LUND LUNDI PAR PARIS
MERC MERCI AMI BAIS BAISERS BAI MIL MILLE TRISTE VAIS BIEN TRES SUIS SEUL ECRIV ECRIVEZ ECR ECRIRE PENS TOI VOUS
NOUS SANS REV REVENU RENTR RENTRE ATT IMPAT FOL FOU SOUFF DESOL PLUS AIMEE NAI PU DES NOUV PART CRAIGN PAS
QU JOI LONG SEM CEP EST ONCLE MORT BENIS CONSOLENT EXQUISES AV VEND JE TE ET DE LA LE MA MON TA TON EN NE
PAS QUE QUI A Y AU AUX UN UNE SERAI SERA VIENS VIENDRAI DEMAIN JOUR JOURS SOIR MATIN HEURE BAISE EMBRASSE
TENDR TENDRES MALH MALHEUREUX MALHEUREUSE ATTENDS ATTENDRE TOUT TOUS JAMAIS ENCORE BIENTOT RETOUR""".split()
lex = {}
for t in TOK:
    lex[t] = len(t) ** 1.3 if len(t) > 1 else 0.3
MAXL = max(map(len, lex))
AZ = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
args = sys.argv[1:]
R = int(args[0]); ITERS = int(args[1])
dig = "--digits" in args
pun = "--punct" in args
texts = ["".join(c for c in v if c.isalpha() or (dig and c.isdigit()) or (pun and c in ";?")) for v in NEW.values()]
if "--calib" in args:
    _P = ["TRISTEVOUSADTOUJVBDESNOUVMTENBAI", "RECLETRSTEBENTADVBMBREVBIENTPAR", "ECRIVPARPRAVVENDTADVBMBRECLET",
          "PARTLUNDCRAIGNPASECRTADVBMB", "RECLETNULCHASSPENSQTOITADFOLVBMB", "MERCLETAMIADORRENTRLUNDPARVBMB"]
    _r = random.Random(9); _perm = list("abcdefghijklmnopqrstuvwxyz"); _r.shuffle(_perm)
    texts = ["".join(_perm[ord(c) - 65] for c in p) for p in _P]
if "--rev" in args:
    texts = [t[::-1] for t in texts]
syms = sorted(set("".join(texts)))
sidx = {c: i for i, c in enumerate(syms)}
enc = [[sidx[c] for c in t] for t in texts]
occ = [[k for k, e in enumerate(enc) if i in e] for i in range(len(syms))]
ns = len(syms)


def cover(p):
    n = len(p)
    best = [0.0] * (n + 1)
    for i in range(1, n + 1):
        b = best[i - 1]
        for j in range(max(0, i - MAXL), i):
            v = lex.get(p[j:i])
            if v is not None and best[j] + v > b:
                b = best[j] + v
        best[i] = b
    return best[n]


def seg(p):
    n = len(p)
    best = [(0.0, None)] * (n + 1)
    for i in range(1, n + 1):
        b = (best[i - 1][0], (i - 1, False))
        for j in range(max(0, i - MAXL), i):
            v = lex.get(p[j:i])
            if v is not None and best[j][0] + v > b[0]:
                b = (best[j][0] + v, (j, True))
        best[i] = b
    out = []
    i = n
    while i > 0:
        j, w = best[i][1]
        out.append(p[j:i] if w else p[j:i].lower())
        i = j
    return " ".join(reversed(out))


def run(seed):
    rnd = random.Random(seed)
    if ns <= 26:
        key = list(range(26))
        rnd.shuffle(key)
    else:
        key = [rnd.randrange(26) for _ in range(ns)]
    dec = lambda e: "".join(AZ[key[s]] for s in e)
    part = [cover(dec(e)) for e in enc]
    cur = sum(part)
    best = (cur, key[:])
    T0, T1 = 6.0, 0.2
    for it in range(ITERS):
        T = T0 * (T1 / T0) ** (it / ITERS)
        i = rnd.randrange(ns)
        if ns <= 26:
            j = rnd.randrange(26)
            key[i], key[j] = key[j], key[i]
            ch = set(occ[i]) | (set(occ[j]) if j < ns else set())
        else:
            j = None
            old = key[i]
            key[i] = rnd.randrange(26)
            ch = set(occ[i])
        newp = {k: cover(dec(enc[k])) for k in ch}
        new = cur + sum(newp[k] - part[k] for k in ch)
        if new >= cur or rnd.random() < math.exp((new - cur) / T):
            cur = new
            for k, v in newp.items():
                part[k] = v
            if cur > best[0]:
                best = (cur, key[:])
        else:
            if j is None:
                key[i] = old
            else:
                key[i], key[j] = key[j], key[i]
    return best


t0 = time.time()
res = [run(r * 911 + 5) for r in range(R)]
res.sort(key=lambda x: -x[0])
for sc, key in res[:3]:
    print(round(sc, 1), " ".join(f"{s}={AZ[key[i]]}" for i, s in enumerate(syms)))
    for e in enc:
        print("    ", seg("".join(AZ[key[s]] for s in e)))
print("time", round(time.time() - t0, 1))
