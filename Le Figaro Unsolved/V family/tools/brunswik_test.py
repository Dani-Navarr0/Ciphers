"""Falsification test: is V's book Brunswik (1869) with one of its 'modifications'?
Brunswik groups below were READ BY EYE from the page images extracted by extract_pages.py
(pages/pNNN.png; NNN = 0-based PDF page index). Page index p holds groups (p-33)*100 .. +99 for 0200-8799.
V numbering: code word = stem page + slot; slot index 0..16 for consonants b c d f g j k l m n p r s t v x z
(task text uses 1..17; differences are the same)."""
import itertools, sys
sys.stdout.reconfigure(encoding="utf-8")
CONS = "bcdfgjklmnprstvxz"
def slot(w):  # slot index of a stem+consonant+ending code word, given the stem
    for st in ("dri", "fra", "fle", "mi", "lar", "gal"):
        if w.startswith(st): return CONS.index(w[len(st)])
    raise ValueError(w)

# --- groups read from the scans (word: (group, pdf page index)) ---
G = {
 "etre": (3574, 68), "est": (3532, 68), "et": (3542, 68), "eternel": (3557, 68),
 "retour": (7414, 107), "retourner": (7415, 107), "revenir": (7444, 107), "rever": (7446, 107), "reve": (7436, 107),
 "revoir": (7456, 107), "rien": (7474, 107),
 "amour": (562, 38), "amoureux": (563, 38), "ami": (542, 38), "amitie": (547, 38), "ange": (594, 38), "ame": (530, 38),
 "alors": (507, 38),
 "mon": (5626, 89), "moi": (5615, 89), "moins": (5617, 89), "moment": (5623, 89), "mot": (5663, 89),
 "ton": (8274, 115), "toi": (8262, 115), "tien": (8240, 115), "tes": (8217, 115), "toujours": (8296, 115),
 "tete": (8223, 115), "tour": (8297, 115),
 "sage": (7564, 108), "sagesse": (7566, 108), "samedi": (7590, 108), "sans": (7599, 108),
 "baiser": (999, 42), "avec": (943, 42), "avoir": (970, 42), "aussitot": (906, 42),
 "vouloir": (8765, 120), "vous": (8766, 120), "votre": (8763, 120), "voir": (8738, 120), "vrai": (8771, 120),
 "soir": (7820, 111), "soi": (7813, 111), "soit": (7821, 111), "son": (7856, 111), "souhait": (7879, 111),
 "matin": (5450, 87), "mardi": (5410, 87), "me": (5458, 87), "meme": (5487, 87), "mari": (5415, 87),
 "coeur": (1841, 51),
 "lettre": (5177, 84), "le": (5140, 84), "les": (5171, 84), "leur": (5178, 84),
 "reponse": (7317, 106), "repondre": (7316, 106), "repos": (7320, 106), "reste": (7389, 106),
 "attendre": (860, 41), "attente": (864, 41), "au": (883, 41), "aujourd'hui": (899, 41),
 "un": (8479, 117), "tu": (8449, 117), "triste": (8422, 117), "trop": (8436, 117),
 "aimer": (459, 37), "aller": (495, 37), "aimable": (457, 37),
}
# full runs transcribed from the scans, used for the 'neighbour' predictions
RUN = {
 3558: "eterniser etinceler etincelle etioler etiquette etoffe etoile etonnement etonner etouffer etourderie "
       "etourdi etourdir etrange etranger etrangler etre".split(),                       # p068
 7414: "retour retourner retractation retracter retrait retraite retranchement retrancher retremper retribuer "
       "retribution retroactif retroaction retroceder retrocession retrograde retrograder".split(),  # p107
 552: "a_moins_de_ou_que amollir amollissement amonceler amont(en) amorce amorcer amortir amortissable "
      "amortissement amour amoureux amphigouri amphitheatre amphitryon ample ampleur".split(),  # p038
 5615: "moi moindre moins mois moisson moitie mollesse mollir moment momentane momentanement mon monarchie "
       "monarchiste monceau monde monetaire".split(),                                     # p089
 8262: "toi toile toilette toit tole tolerable tolerance tolerant tolerer tombeau tomber tome ton tondre "
       "tonnage tonne tonneau".split(),                                                   # p115
}
def word_at(g):
    for b, ws in RUN.items():
        if b <= g < b + len(ws): return ws[g - b]
    for w, (n, _) in G.items():
        if n == g: return w
    return "?"

anchors_proven = [("drizo", "etre"), ("flebo", "retour")]
anchors_medium = [("frapa", "amour"), ("miro", "mon"), ("miso", "ton")]

print("== 1. Brunswik groups read (word group pdf-page) ==")
for w, (n, p) in sorted(G.items(), key=lambda x: x[1][0]):
    print(f"  {n:04d} {w:14} p{p:03d}")

print("\n== 2a. Additive modification (D/E): V number = group + k. Same-page differences must equal slot differences ==")
def pred(code, word, other):
    base = G[word][0]; d = slot(other) - slot(code); g = base + d
    return f"{other:6} = {word.upper()}{d:+d} = {g:04d} {word_at(g)}"
for code, word in anchors_proven + anchors_medium:
    stem = [s for s in ("dri", "fra", "fle", "mi") if code.startswith(s)][0]
    others = {"dri": "dribo drico drido drijo driko drilo drimo dripo driso drito drivo drixo",
              "fle": "fleco fledo flego flemo flepo flero fleso fleto flevo flezo",
              "fra": "frabo frada fraga fraja frala frama frasa frata frava fraxa fraza",
              "mi": "mico mido mifo migo mijo milo mipo miro miso mito mivo mixo mizo"}[stem].split()
    print(f" anchor {code} = {word.upper()} ({G[word][0]:04d}):")
    for o in others:
        if o != code: print("    " + pred(code, word, o))
d = G["ton"][0] - G["mon"][0]
print(f" TEST miro/miso: TON-MON in Brunswik = {d} ; required = {slot('miso')-slot('miro')}  -> {'PASS' if d==1 else 'FAIL'}")

print("\n== 2b. Cross-page test, pages = contiguous blocks of M numbers (M=17 as in the date code) ==")
pairs = [("drizo","etre","flebo","retour"), ("drizo","etre","frapa","amour"), ("flebo","retour","frapa","amour"),
         ("drizo","etre","miro","mon"), ("flebo","retour","miro","mon")]
for a, wa, b, wb in pairs:
    dg = G[wb][0] - G[wa][0]; ds = slot(b) - slot(a)
    ok17 = (dg - ds) % 17 == 0
    okM = [M for M in range(17, 1000) if (dg - ds) % M == 0]
    okMw = [M for M in range(17, 1000) if (dg - ds - 10000) % M == 0 or (dg - ds + 10000) % M == 0]
    print(f" {b}-{a}: Brunswik diff {dg}, slot diff {ds}; (dg-ds)={dg-ds} mod 17 = {(dg-ds)%17} -> "
          f"{'PASS' if ok17 else 'FAIL'}; page sizes 17..999 that pass: {okM[:8]} (with mod-10000 wrap: {okMw[:8]})")

print("\n== 2c. Transposition modifications A/B (all 24 digit permutations), alone or followed/preceded by + k ==")
def perm(g, p):
    s = f"{g:04d}"; return int("".join(s[i] for i in p))
perms = list(itertools.permutations(range(4)))
# (i) transpose then add k: N = pi(G)+k  -> differences pi(G1)-pi(G2) must equal slot differences (k cancels)
mt = [p for p in perms if (perm(8274, p) - perm(5626, p)) % 10000 == 1]
print(f" transpose-then-add: permutations with pi(TON)-pi(MON) = 1: {len(mt)} of 24")
c17 = [p for p in perms if (perm(7414, p) - perm(3574, p) - 1) % 17 == 0]
print(f" transpose-then-add, 17-blocks, ETRE/RETOUR residue test: {len(c17)} of 24 pass (chance 24/17 = {24/17:.1f}): {c17}")
# (ii) add k then transpose: N = pi(G+k)
n_mt = 0; n_both = 0; n17 = 0; tot = 0
for p in perms:
    for k in range(10000):
        tot += 1
        a = perm((8274 + k) % 10000, p) - perm((5626 + k) % 10000, p)
        r = (perm((7414 + k) % 10000, p) - perm((3574 + k) % 10000, p) - 1) % 17 == 0
        n17 += r
        if a % 10000 == 1:
            n_mt += 1; n_both += r
print(f" add-then-transpose: (pi,k) with N(TON)-N(MON)=1: {n_mt} of {tot}; also passing ETRE/RETOUR 17-block test: {n_both}")
print(f" add-then-transpose: ETRE/RETOUR 17-block test alone passes {n17} of {tot} = {n17/tot:.3f} (chance 1/17 = {1/17:.3f})")

print("\n== 2d. Brunswik verb forms: one V word for a verb form is not Brunswik usage ==")
print(" Brunswik writes a verb form as TWO groups: infinitive + conjugation group (0100-0179), e.g. 'sois' = 3574 + 0112,")
print(" 'veux' = 8765 + 0101. V's frame 'drivo drizo milo' / 'drivo ETRE milo' (18961004-V) has no group in 0100-0199 position.")

print("\n== 2e. The one transposition that passes the ETRE/RETOUR 17-block test: what it puts on the dri and fle pages ==")
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from brunswik_pages import WORDS
for p in c17:
    inv = [p.index(i) for i in range(4)]
    for code, word in (("drizo", "etre"), ("flebo", "retour")):
        st = code[:3]; base = perm(G[word][0], p)
        used = {"dri": "bcdjklmpstvxz", "fle": "bcdgmprstvz"}[st]
        out = []
        for c in used:
            g = perm((base + CONS.index(c) - slot(code)) % 10000, inv)
            out.append(f"{st}{c}o={g:04d} {WORDS.get(g, '?')}")
        print(f" pi={p} (swap last two digits), anchor {code}={word.upper()}:\n    " + "\n    ".join(out))
