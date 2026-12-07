"""Independent mechanical check of the One writer key on 18810607-8, 18810517, 18860127-U.
Own code; reads only corpus.json (plus scan-based transcriptions typed by the verifier)."""
import json, sys

CORPUS = r"C:\Users\daniel.navarro\Documents\Figaro_work\corpus.json"
corpus = {a['ref']: a for a in json.load(open(CORPUS, encoding='utf-8'))}

# key_spec: cipher symbol -> plain
STD = {}
pairs = "7=A 1=B 3=C 4=D 6=E 2=F a=G m=H 5=I n=J d=K 0=L 8=M c=N r=O b=P s=Q e=R t=S f=T p=U j=V h=W l=X g=Y k=Z"
for p in pairs.split():
    c, v = p.split('=')
    STD[c] = v
assert len(STD) == 26 and len(set(STD.values())) == 26

V1881 = dict(STD)
V1881.update({'9': 'O', 'l': 'O', 'i': 'U', 'G': 'Y', 'O': 'L'})


def decode(text, key):
    out = []
    for ch in text:
        out.append(key.get(ch, ch))
    return ''.join(out)


def show(ref, key, ct_override=None, heading_clear=1):
    ct = ct_override if ct_override is not None else corpus[ref]['ct']
    toks = ct.split(' ')
    res = []
    for i, t in enumerate(toks):
        if i < heading_clear:   # heading kept in clear
            res.append(t)
        else:
            res.append(decode(t, key))
    return ct, ' '.join(res)


if __name__ == '__main__':
    for ref in ('18810607-8', '18810517', '18860127-U'):
        print(ref, 'corpus ct:', corpus[ref]['ct'])

    # 18810607-8: scan grouping (verifier reading of the scan)
    scan_607 = "8 — 46cf5tf 2e547G f6c 08j6 Gli 467e0G 0m.ff06 h526 t78645 tl 27e."
    # check that scan grouping has the same symbol sequence as the corpus
    a = corpus['18810607-8']['ct'].replace(' ', '').replace('\ufffd', '—')
    b = scan_607.replace(' ', '')
    print('607 same symbols as corpus (spaces removed):', a == b, repr(a), repr(b))
    print('607 V1881:', show('18810607-8', V1881, scan_607, heading_clear=2)[1])
    print('607 STD  :', show('18810607-8', STD, scan_607, heading_clear=2)[1])

    # 18810517: corpus has b6et75, scan shows b6ct75 (verifier check)
    print('517 corpus V1881:', show('18810517', V1881, heading_clear=0)[1])
    scan_517 = corpus['18810517']['ct'].replace('b6et75', 'b6ct75')
    print('517 scan   V1881:', show('18810517', V1881, scan_517, heading_clear=0)[1])
    print('517 scan   STD  :', show('18810517', STD, scan_517, heading_clear=0)[1])

    # 18860127-U
    scan_127 = corpus['18860127-U']['ct'].replace('s. sw', 's.sw').replace('\ufffd', '—')
    print('127 scan STD  :', show('18860127-U', STD, scan_127, heading_clear=2)[1])
    print('127 scan V1881:', show('18860127-U', V1881, scan_127, heading_clear=2)[1])
