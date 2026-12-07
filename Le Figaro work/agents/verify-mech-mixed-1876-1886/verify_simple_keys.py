"""Independent mechanical verification of the 'Simple keys' family (4 ads).
Written from the key_spec only; does not use the solver's scripts.
"""
import json, re, string

CORPUS = r"C:\Users\daniel.navarro\Documents\Figaro_work\corpus.json"
ads = {a['ref']: a['ct'] for a in json.load(open(CORPUS, encoding='utf-8'))}
AZ = string.ascii_uppercase

# ---- keys, built directly from key_spec text ----
# 18841009-K4: digits 0=N 2=U 3=O 4=I 5=E 6=A 7=M 8=R; every letter (any case) -> previous letter of A-Z
K4 = {'0': 'N', '2': 'U', '3': 'O', '4': 'I', '5': 'E', '6': 'A', '7': 'M', '8': 'R'}
for i in range(1, 26):
    K4[AZ[i]] = AZ[i - 1]
    K4[AZ[i].lower()] = AZ[i - 1]
# 18840407-K2K: 3=A 5=E 2=I 4=O 7=U, letters themselves
K2K = {'3': 'A', '5': 'E', '2': 'I', '4': 'O', '7': 'U'}
for c in AZ:
    K2K[c] = c; K2K[c.lower()] = c
# 18810818: 1=A 2=E 3=I 4=O 5=U 7=M 8=N 9=R
RAB = {'1': 'A', '2': 'E', '3': 'I', '4': 'O', '5': 'U', '7': 'M', '8': 'N', '9': 'R'}
for c in AZ:
    RAB[c] = c; RAB[c.lower()] = c
# 18810618-83: 8=A 0=B o=B 7=C 2=D 4=E 1=F 6=G 3=I 5=L b=M c=N g=O d=P e=R f=S h=T x=U
IT = {'8': 'A', '0': 'B', 'o': 'B', '7': 'C', '2': 'D', '4': 'E', '1': 'F', '6': 'G', '3': 'I',
      '5': 'L', 'b': 'M', 'c': 'N', 'g': 'O', 'd': 'P', 'e': 'R', 'f': 'S', 'h': 'T', 'x': 'U'}


def dec_token(tok, key):
    """Decrypt one whitespace token; characters without a key entry are kept and flagged."""
    out, unk = [], []
    for ch in tok:
        if ch in key:
            out.append(key[ch])
        else:
            out.append(ch)
            if ch.isalnum():
                unk.append(ch)
    return ''.join(out), unk


def run(ref, key, clear_tokens):
    ct = ads[ref]
    toks = ct.split()
    res = []
    for i, t in enumerate(toks):
        if i in clear_tokens:
            res.append((t, t, 'clear'))
        else:
            d, unk = dec_token(t, key)
            res.append((t, d, 'UNKEYED:' + ''.join(unk) if unk else ''))
    print('=' * 100)
    print(ref)
    print('CT :', ct)
    for t, d, f in res:
        print(f'   {t:15s} -> {d:15s} {f}')
    print('DEC:', ' '.join(d for _, d, _ in res))
    return [d for _, d, _ in res]


# token indices to keep in clear
# K4: 'K.' '4.' '—' (dash, mojibake in corpus) and '10' are clear
k4 = run('18841009-K4', K4, clear_tokens={0, 1, 2, 12})
k2k = run('18840407-K2K', K2K, clear_tokens=set())
rab = run('18810818', RAB, clear_tokens={0})
it = run('18810618-83', IT, clear_tokens={0})

claims = {
    '18841009-K4': "K. 4. — SAMEDI A L'HEURE Q UE TU ECRIRAS DEVANT ME 10 DU BOULEVARD DES INVALIDES EN VOITURE FERM.EE. TON GEORGES.",
    '18840407-K2K': "KIK: QUINAS GANAS TINCH D DEVORARTE... HAAAM! K FEU? EEERIU AMBOISE I X.",
    '18810818': "Rab CONFIANCE AIME TOUJOURS.",
    '18810618-83': "83. CAPITO. BENE. MIA. ADORATA. LUCIA. COMPRA. SEMPRE. FIGARO. SABATO.E. MARTEDI. TI. MANDO. UN. BACIO. T.",
}
mine = {'18841009-K4': k4, '18840407-K2K': k2k, '18810818': rab, '18810618-83': it}
print('=' * 100)
for ref, claim in claims.items():
    ctoks = claim.split()
    m = mine[ref]
    print(ref, 'claim tokens', len(ctoks), 'my tokens', len(m))
    # normalise: uppercase, drop mojibake dash
    norm = lambda s: s.upper().replace('\ufffd', '—')
    a = [norm(x) for x in m]
    b = [norm(x) for x in ctoks]
    import difflib
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op != 'equal':
            print('   DIFF', op, a[i1:i2], '<->', b[j1:j2])
