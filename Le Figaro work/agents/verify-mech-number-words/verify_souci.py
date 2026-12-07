"""Independent verifier for the claimed Souci 1875 key (number -> letter table).
Reads ciphertexts from corpus.json directly; does not use the solver's code.
"""
import json, re, sys
from collections import Counter

CORPUS = r"C:\Users\daniel.navarro\Documents\Figaro_work\corpus.json"
REFS = ["18750923-5", "18750826-Souci"]

# Claimed table, typed from the key_spec text
KEY = {0: 'R', 1: 'E', 2: 'M', 3: 'U', 4: 'A', 5: 'S', 7: 'I', 8: 'T', 9: 'N',
       11: 'P', 13: 'V', 17: 'Q', 20: 'C', 24: 'D'}

CLAIMED = {
    "18750923-5": "S. ERAI — PARI — VENDREDI — ECRI — SUI — INQUIET — DUNE — ?E — 28 (?) — TAIME.",
    "18750826-Souci": "SOUCI. — Etais DUNE, quand lettre arrivée, ma réponse arrivée trop tard pour être remise SUI — P?ESIER, j'écris PAR — ?VER, quand viens-tu? t'aime.",
}

with open(CORPUS, encoding='utf-8') as f:
    data = json.load(f)
if isinstance(data, dict):
    items = data.get('ads') or list(data.values())
else:
    items = data
by_ref = {d['ref']: d for d in items}

TOK = re.compile(r'\d+(?:\.\d+)*')

def dec_group(g):
    out = []
    for n in g.split('.'):
        out.append(KEY.get(int(n), '?'))
    return ''.join(out)

usage = Counter()
nsym = 0
for ref in REFS:
    ct = by_ref[ref]['ct']
    print('REF', ref)
    print(' CT :', ct)
    groups = TOK.findall(ct)
    for g in groups:
        for n in g.split('.'):
            usage[int(n)] += 1
            nsym += 1
    print(' groups:', [(g, dec_group(g)) for g in groups])
    print(' DEC:', TOK.sub(lambda m: dec_group(m.group(0)), ct))
    print(' CLM:', CLAIMED[ref])
    print()

print('symbol usage (number: count):', sorted(usage.items()))
print('total enciphered symbols:', nsym, ' distinct numbers:', len(usage))
print('numbers not in KEY:', [n for n in usage if n not in KEY])
print('KEY entries unused:', [n for n in KEY if n not in usage])
# Is the mapping injective?
inv = Counter(KEY.values())
print('letters with >1 number:', [l for l, c in inv.items() if c > 1])
