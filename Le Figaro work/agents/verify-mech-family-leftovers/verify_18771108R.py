"""Independent mechanical check of the claimed R letters key on 18771108-R.
Own decoder: key taken from the key_spec text (cipher -> plain), applied to corpus.json ciphertext.
"""
import json, re, sys

CORPUS = r"C:\Users\daniel.navarro\Documents\Figaro_work\corpus.json"
REF = "18771108-R"
CLAIM = "R. 4. BON, NESNO, UVEL, LESV, OYAGEAV, EC, U?ES, ??TV, ENA?, SPORTUGAL."

# key_spec: a->R b->U c->S d->Y f->V g->T k->P l->N m->O n->L s->A t->C u->B v->E x->G
SPEC = "a->R b->U c->S d->Y f->V g->T k->P l->N m->O n->L s->A t->C u->B v->E x->G"
KEY = {}
for tok in SPEC.split():
    c, p = tok.split("->")
    assert c not in KEY
    KEY[c] = p
# check the key is a proper (injective) substitution
vals = list(KEY.values())
print("key entries:", len(KEY), "distinct plain:", len(set(vals)))
assert len(set(vals)) == len(vals)

corpus = json.load(open(CORPUS, encoding="utf-8"))
ad = [e for e in corpus if e["ref"] == REF][0]
ct = ad["ct"]
print("CT   :", ct)

# heading 'R. 4. ' in clear
head = "R. 4. "
assert ct.startswith(head)
body = ct[len(head):]
out = head + "".join(KEY.get(ch.lower(), "?") if ch.isalpha() else ch for ch in body)
print("MINE :", out)
print("CLAIM:", CLAIM)
print("identical:", out == CLAIM)

# token by token
mt = out.split()
ctoks = CLAIM.split()
print("token count mine/claim:", len(mt), len(ctoks))
for i, (a, b) in enumerate(zip(mt, ctoks)):
    print(f"{i:2d} {ct.split()[i]:12s} {a:12s} {b:12s} {'OK' if a == b else 'DIFF'}")

# letter usage in the body: which cipher letters occur, which are unknown
letters = [ch.lower() for ch in body if ch.isalpha()]
from collections import Counter
cnt = Counter(letters)
print("cipher letters used:", sorted(cnt.items()))
print("unknown letters:", sorted(set(letters) - set(KEY)))
print("key letters not used in this ad:", sorted(set(KEY) - set(letters)))
run = "".join(KEY.get(ch, "?") for ch in letters)
print("run-on plain:", run)
