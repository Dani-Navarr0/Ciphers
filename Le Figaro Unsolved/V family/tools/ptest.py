"""Corpus test of every P-series code word (same scoring as glosstest.py; P abbreviations expanded).
python -I ptest.py p_ads.txt   (needs decrypted.json from fetch_db.py in this folder)"""
import json,re,collections,unicodedata,sys
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if c.isalpha())
import os
HERE=os.path.dirname(os.path.abspath(__file__))
rows=json.load(open(os.path.join(HERE,"decrypted.json"),encoding='utf8'))
bi=collections.Counter(); uni=collections.Counter()
for r in rows:
  for sent in re.split(r'[.!?;:—\n]',r['text']):
    t=[norm(x) for x in re.findall(r"[^\W\d_]+",sent)]; t=[x for x in t if x]
    uni.update(t); bi.update(zip(t,t[1:]))
CODES=set('abado abago abalo acamo acapo acaro accamo accaro adito adivo bado cafou camam carne caron casa caton cobro colmo corno cosio doca dora elvir epir evin evir fora guro guto guvo guxo ita ivo iza lamo lemon reman retan revan oideto cam ibis'.split())
AB={'esp':'espere','att':'attends','av':'avec','bes':'besoin','enc':'encore','b':'bien','inv':'invariablement','t':'te','fr':'frere','ds':'dans','m':'mon','meil':'meilleur','jam':'jamais','part':'partout','exact':'exactitude','renseign':'renseignements','dern':'derniere','l':'lettre','rep':'reponse','quest':'question','exq':'exquise','imp':'impatiemment','apr':'apres','coll':'collation','prob':'probablement','voudr':'voudrais','souv':'souvenir','four':'fourrure','pr':'pour','impl':'implore','vis':'visite','rem':'remercie','heur':'heureux','am':'amour','proj':'projet','surpr':'surprise','par':'paroles','touj':'toujours','auc':'aucun','fav':'favorable','dej':'deja','arr':'arreter','suppl':'supplie','renc':'rencontrer','des':'desir','ard':'ardent','diff':'difficile','souh':'souhaite','suc':'succes','pl':'plus','prof':'profond','amit':'amities','inalt':'inalterable','aff':'affection','patienc':'patience','ardem':'ardemment','tendres':'tendres'}
ads=[]
for l in open(sys.argv[1],encoding='utf8'):
  r,t=l.split('|',1); w=[norm(x) for x in t.split()][1:]
  ads.append([AB.get(x,x) for x in w if x])
def clear(x): return x and x not in CODES and uni[x]>0
cands=[w for w,c in uni.items() if c>=5 and len(w)>2]
for X in sorted(CODES):
  ctx=[]
  for w in ads:
    for i,x in enumerate(w):
      if x==X:
        p=w[i-1] if i>0 and clear(w[i-1]) else None; n=w[i+1] if i+1<len(w) and clear(w[i+1]) else None
        if p or n: ctx.append((p,n))
  if len(ctx)<2: continue
  sc=lambda N: sum((p is not None and bi[(p,N)]>0)+(n is not None and bi[(N,n)]>0) for p,n in ctx)
  s=sorted(((sc(N),uni[N],N) for N in cands),reverse=True)
  top=s[0][0]; best=[N for v,_,N in s if v==top]
  print(f"{X}: {len(ctx)} ctx {ctx[:4]} | top score {top}/{2*len(ctx)}: {len(best)} words {best[:12]}")
