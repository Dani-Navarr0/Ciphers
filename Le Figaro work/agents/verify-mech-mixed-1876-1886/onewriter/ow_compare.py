"""Token-by-token comparison of the verifier's own decryption with the claimed raw decryptions."""
import json
import importlib.util, os

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('ow', os.path.join(here, 'ow_verify_decode.py'))
ow = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ow)

DASH = '—'
corpus = ow.corpus


def norm(s):
    return s.replace('�', DASH)


cases = [
    # ref, scan transcription (verifier's reading of the scan), key, number of clear heading tokens, claimed raw
    ('18810607-8', '8 — 46cf5tf 2e547G f6c 08j6 Gli 467e0G 0m.ff06 h526 t78645 tl 27e.', ow.V1881, 2,
     '8 — DENTIST FRIDAY TEN LMVE YOU DEARLY LH.TTLE WIFE SAMEDI SO FAR.'),
    ('18810517', 'O9i5t. b6ct75 f6 m75e 6c e6j6 f75n6 6c39e. znoxu.', ow.V1881, 0,
     'LOUIS. PENSAI TE HAIR EN REVE TAIJE ENCOR. znoxu.'),
    ('18860127-U', 'U — 8r je 35 10 6tf 87 tl 87 mod s.sw sp6 n74re6.', ow.STD, 2,
     'U — MO VR CI BL EST MA SX MA HoK Q.Qw QUE JADORE.'),
]

for ref, scan, key, nclear, claim in cases:
    corp = norm(corpus[ref]['ct'])
    same_symbols = corp.replace(' ', '') == scan.replace(' ', '')
    print(f'== {ref}  corpus ct: {corp}')
    print(f'   scan reading: {scan}  (same symbol sequence as corpus, spaces ignored: {same_symbols})')
    toks = scan.split(' ')
    mine = [t if i < nclear else ow.decode(t, key) for i, t in enumerate(toks)]
    ctoks = claim.split(' ')
    print('   mine :', ' '.join(mine))
    print('   claim:', claim)
    if len(mine) != len(ctoks):
        print('   TOKEN COUNT DIFFERS', len(mine), len(ctoks))
    diffs = [(i, toks[i], m, c) for i, (m, c) in enumerate(zip(mine, ctoks)) if m != c]
    print('   tokens:', len(toks), ' differing:', diffs)
