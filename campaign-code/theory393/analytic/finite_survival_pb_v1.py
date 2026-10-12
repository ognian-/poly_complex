"""Exact finite-survival tree PB, with an explicitly chosen homogeneous tail."""
import itertools,json
from pathlib import Path
from sage.all import QQ,AA,NumberField,PolynomialRing,matrix,vector
D=Path(__file__).parent
K=NumberField(PolynomialRing(QQ,'x').gen()**2-1609,'r',embedding=AA(1609).sqrt());r=K.gen()
Q=matrix(K,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]])
P=matrix(K,[[K(67)/36-r/36,-K(31)/36+r/36],[-K(41)/160+3*r/160,K(201)/160-3*r/160]])
mu=vector(K,[QQ(3)/7,QQ(4)/7]);b=vector(K,[K(1)/2+13*r/3218,K(1)/2-13*r/3218]);e=vector(K,[(r-23)/30,(53-r)/30])
def construct(H,depth):
 hs=[vector(K,[1,1])]
 for j in range(H): hs.append(Q*hs[-1])
 Z=mu*hs[H]; pi=vector(K,[mu[i]*hs[H][i]/Z for i in [0,1]])
 transitions=[matrix(K,2,2,lambda i,j:Q[i,j]*hs[H-n-1][j]/hs[H-n][i]) for n in range(H)]
 def mass(w):
  if not w:return K(1)
  z=pi[w[0]]
  for j in range(1,len(w)):z*= (transitions[j-1] if j<=H else P)[w[j-1],w[j]]
  return z
 words=list(itertools.product(range(2),repeat=depth)); masses=[mass(w)for w in words]
 assert sum(masses)==1
 # Independently apply opposing-child averaging, not the spectral expansion.
 def apply(v):
  out=vector(K,len(words))
  for k in range(depth):
   for w in itertools.product(range(2),repeat=k):
    ids=[[i for i,u in enumerate(words)if u[:k+1]==w+(j,)]for j in [0,1]];ms=[mass(w+(j,))for j in [0,1]]
    av=[sum(masses[i]*v[i]for i in ids[j])/ms[j]for j in [0,1]];weight=mass(w)**-3
    for j in [0,1]:
     for i in ids[j]:out[i]+=weight/ms[j]*(v[i]-av[1-j])
  return out
 rows=[];vectors=[]
 for k in range(depth):
  for w in itertools.product(range(2),repeat=k):
   m=mass(w);ms=[mass(w+(j,))for j in[0,1]]
   v=vector(K,[ms[1]/m if u[:k+1]==w+(0,) else -ms[0]/m if u[:k+1]==w+(1,) else 0 for u in words])
   lam=m**-4/((ms[0]/m)*(ms[1]/m))+sum(mass(w[:a])**-3/mass(w[:a+1])for a in range(k))
   assert apply(v)==lam*v and AA(lam)>0
   assert sum(masses[i]*v[i]for i in range(len(words)))==0
   rows.append({'word':''.join(map(str,w)),'mass':str(m),'lambda':str(lam)});vectors.append(v)
 assert apply(vector(K,[1]*len(words)))==0
 assert matrix(K,[list(v)for v in vectors]+[[1]*len(words)]).rank()==len(words)
 # Cylinder identity directly from killed paths for complete survival horizon.
 if depth==H+1:
  for w,m in zip(words,masses):assert m==mu[w[0]]*__import__('math').prod(Q[w[j-1],w[j]]for j in range(1,depth))/Z
 return {'horizon':H,'depth':depth,'initial':list(map(str,pi)),'survival_probability':str(Z),'transitions':[[list(map(str,row))for row in T]for T in transitions],'leaf_masses':list(map(str,masses)),'eigenvalues':rows,'basis_rank':len(words),'root_lambda':rows[0]['lambda'],'root_distinct_from_bulk':K(rows[0]['lambda'])!=K(1609)/360,'root_distinct_from_endpoint':K(rows[0]['lambda'])!=(707+19*r)/360,'time_inhomogeneous':transitions[0]!=transitions[-1],'tail_after_horizon':'explicit P extension; not determined by finite-survival event alone'}
if __name__=='__main__':
 rows=[construct(7,4),construct(7,8),construct(5,6)]
 out={'schema':'Theory393FiniteSurvivalPB-v1','rows':rows,'event_label':'soft-cemetery survival through named horizon; original physical event unidentified','finite_state_exact':True,'chosen_infinite_extension_dimension':'1/2; common positive P tail, finite prefix Perron residue proof','physical_event_map':False,'automatic_promotions':0,'native_composition':False}
 (D/'finite-survival-pb-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'checks':[(x['horizon'],x['depth'],x['basis_rank'],x['root_lambda'])for x in rows],'automatic_promotions':0},indent=2))
