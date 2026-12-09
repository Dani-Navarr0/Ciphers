"""Test a gloss X = G against the 2,877 decrypted Figaro ads (decrypted.json from fetch_db.py, in this folder).
For each code word, its contexts with a clear or proven neighbour are collected; every corpus word seen 5+ times is
scored by how many of those contexts it forms an attested word pair in. Prints the score of the gloss, how many
words score higher or equal, and the top words.  python -I glosstest.py v_ads.txt"""
import json,re,collections,unicodedata,sys
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if c.isalpha() or c=="'" ) if s else s
import os
HERE=os.path.dirname(os.path.abspath(__file__))
rows=json.load(open(os.path.join(HERE,"decrypted.json"),encoding='utf8'))
bi=collections.Counter(); uni=collections.Counter()
for r in rows:
  for sent in re.split(r'[.!?;:—\n]',r['text']):
    t=[norm(x) for x in re.findall(r"[^\W\d_]+",sent)]
    t=[x for x in t if x]
    uni.update(t); bi.update(zip(t,t[1:]))
CODE=re.compile(r"(lar|dri|fra|gal|ga|fle|nu|mi|er|es|des|ca.r|di.r|ru|du|to|ce|co|da|or|ar|b[aeiou]|a)[bcdfgjklmnprstvxz][oaiue]s?")
EQ={'drizo':'etre','flebo':'retour','ret':'retour','touj':'toujours','tonj':'toujours','att':'attends','av':'avec','enc':'encore','supp':'supplie','suppl':'supplie','pr':'pour','abs':'absolument','absol':'absolument','muay':'sage','mudy':'sage','utay':'ange','maint':'maintenant','etern':'eternellement','pens':'pense','ador':'adore','compri':'compris','plutot':'plutot','cheri':'cheri','verite':'verite','meme':'meme','desires':'desires'}
ads=[]
for l in open(sys.argv[1],encoding='utf8'):
  r,t=l.split('|',1); w=[norm(x.strip('.,;:!?—-')) for x in t.split()]; w=[x for x in w if x and x!='v']
  w=[EQ.get(x,x) for x in w]
  w=[None if (CODE.fullmatch(x) and x not in EQ.values()) or len(x)<2 and x not in ('a','y') else x for x in w] if False else w
  ads.append(w)
def clear(x): return x and not CODE.fullmatch(x) and (uni[x]>0)
cands=[w for w,c in uni.items() if c>=5]
HYP={'frapa':'amour','miro':'mon','drilo':'sois','drivo':'veux','milo':'toi','miso':'ton','galda':'toute','larzo':'toujours','flepo':'depart','fleco':'rester','desdo':'aussi','nuba':'ami','larso':'ton','drijo':'suis','mico':'tienne','mijo':'moi','frata':'ame','erbo':'mon'}
for X,G in HYP.items():
  ctx=[]
  for w in ads:
    for i,x in enumerate(w):
      if x==X:
        p=w[i-1] if i>0 and clear(w[i-1]) else None; n=w[i+1] if i+1<len(w) and clear(w[i+1]) else None
        if p or n: ctx.append((p,n))
  if not ctx: print(X,'no clear context'); continue
  def sc(N): return sum((p is not None and bi[(p,N)]>0)+(n is not None and bi[(N,n)]>0) for p,n in ctx)
  scores=sorted(((sc(N),uni[N],N) for N in cands),reverse=True)
  g=sc(G); better=sum(1 for s,_,_ in scores if s>g); tie=sum(1 for s,_,_ in scores if s==g)
  print(f"{X}={G}: contexts {len(ctx)} {ctx[:6]} | score {g}, words scoring higher {better}, equal {tie} of {len(cands)} | top: {[N for s,_,N in scores[:8]]}")
