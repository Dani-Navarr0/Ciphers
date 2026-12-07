import sys, random, re
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

KEY = {'o': 'A', 'q': 'Z', 'b': 'X'}
KEY.update(zip('9876543210', 'BCDEFGHIJK'))
KEY.update(zip('mlkjihgfedc', 'LMNOPQRSTUV'))

ct = '16eo2l6lodc6e676f2g6og76ll6ke6ee6c6db68g2f'
pt = ''.join(KEY[c] for c in ct)
print('plain :', pt, len(ct), 'symbols,', len(set(ct)), 'distinct')
s0 = F.score(pt)
print('score claimed key:', s0, 'per char', s0 / len(pt))

# 1) same key, shuffled ciphertext
random.seed(1)
sh = []
for _ in range(2000):
    c = list(ct); random.shuffle(c)
    sh.append(F.score(''.join(KEY[x] for x in c)))
print('shuffled ct, same key: max %.1f mean %.1f' % (max(sh), sum(sh) / len(sh)))

# 2) rival keys of the same shape: cipher sequence rotated against the alphabet
plain_alpha = 'ABCDEFGHIJKLMNOPQRSTUVXZ'
cipher_seq = 'o9876543210mlkjihgfedcbq'
for r in range(1, len(cipher_seq)):
    k = dict(zip(cipher_seq, plain_alpha[r:] + plain_alpha[:r]))
    s = F.score(''.join(k[x] for x in ct))
    if r < 4 or r > len(cipher_seq) - 4:
        print('rotation', r, round(s, 1), ''.join(k[x] for x in ct))

# 3) free annealer on this single ad: what can a free key make of 43 symbols?
best = F.solve([ct], language="french", homophonic=False, passes=2, steps=300_000)
for fit, key, plains, alphabet in best[:3]:
    print('anneal', fit, plains[0], 'score', round(F.score(plains[0]), 1))

# 4) which corpus ads read well with this fixed key? (cheap scan)
rows = []
for a in F.corpus():
    t = F.cipher_part(a['ct'])
    toks = re.findall(r'[0-9a-z]+', t)
    enc = ''.join(x for x in toks if re.search(r'\d', x) and re.search(r'[a-z]', x))
    if len(enc) < 12:
        continue
    p = ''.join(KEY.get(c, '?') for c in enc)
    if '?' in p and p.count('?') > 2:
        continue
    rows.append((F.score(p.replace('?', 'E')) / len(p), a['ref'], p))
rows.sort(reverse=True)
for r in rows[:12]:
    print('%.3f %s %s' % r)
