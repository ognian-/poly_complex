"""Replay only frozen elementary operations; no pivot selection or Smith engine."""
import json,gzip,pathlib,math,time
P=pathlib.Path(__file__).parent;out=[]
for kind in ['A2-42','A3-211']:
 start=time.time();x=json.load(gzip.open(P/f'{kind}-matrix-v1.json.gz'));R=[dict(r)for r in x['rows']];c=json.load(gzip.open(P/f'{kind}-certificate-v1.json.gz'));operations=0
 def comb(a,b,s,t):return{k:v for k in a.keys()|b.keys()if(v:=s*a.get(k,0)+t*b.get(k,0))}
 for p in c['certificate']:
  for q in p['preceding']:
   typ,i,j,*v=q
   if typ=='r':
    s,t,u,v=v;assert s*v-t*u==1;a,b=R[i].copy(),R[j].copy();R[i]=comb(a,b,s,t);R[j]=comb(a,b,u,v)
   elif typ=='c':
    s,t,u,v=v;assert s*v-t*u==1
    for r in R:
     a,b=r.get(i,0),r.get(j,0);a,b=s*a+t*b,u*a+v*b
     if a:r[i]=a
     else:r.pop(i,None)
     if b:r[j]=b
     else:r.pop(j,None)
   else:assert typ=='a';R[i]=comb(R[i],R[j],1,1)
   operations+=1
  i,j,d=p['row'],p['column'],p['pivot'];assert R[i].get(j)==d and R[i]==dict(p['pivot_row']);pivot=R[i].copy()
  for k,q in p['row_eliminations']:
   assert R[k].get(j,0)==q*d;R[k]=comb(R[k],pivot,1,-q);operations+=1
  assert not any(j in r for k,r in enumerate(R)if k!=i)
  assert all(v%d==0 for v in pivot.values());R[i]={} # implicit unimodular column clearing c_l -= (pivot[l]/d)c_j
 assert not any(R) and c['finished'];sf=[abs(p['pivot'])for p in c['certificate']];assert all(v==1 for v in sf)
 out.append(dict(block=kind,rank=len(sf),smith=sf,operations_replayed=operations,residual_zero=True,elapsed_seconds=time.time()-start));print('PASS',kind,len(sf),operations,flush=True)
(P/'cm11-certificate-replay-v1.json').write_text(json.dumps(dict(rows=out,independent_algorithm=True,independent_agent=False,automatic_promotions=0),indent=2))
