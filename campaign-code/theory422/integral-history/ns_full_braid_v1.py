"""Complete B_2(Sigma_49,1) presentation coefficient/Fox/bar2 checker.
The abstract surface generators have actual retained homology labels; geometric
loop/tether realization is a distinct input, not claimed by the labels alone.
"""
from pathlib import Path
from collections import defaultdict,Counter
from itertools import combinations
import json,gzip
D=Path(__file__).parent
old=json.load(open('campaign-code/theory421/integral-history/ns-braid-chains-v1.json'))
T=old['symplectic_basis_rows'];g=49;N=98;zero=(0,)*N;one=(0,zero)
def pairing(a,b):return sum(a[2*j]*b[2*j+1]-a[2*j+1]*b[2*j]for j in range(g))
def mul(a,b):return a[0]+b[0]+pairing(a[1],b[1]),tuple(x+y for x,y in zip(a[1],b[1]))
def inv(a):return -a[0],tuple(-x for x in a[1])
def sparse(a):return[a[0],[[i,x]for i,x in enumerate(a[1])if x]]
def wordinv(w):return[-j for j in reversed(w)]
def comm(a,b):return a+b+wordinv(a)+wordinv(b)
gens=[(1,zero)]+[(0,tuple(int(i==j)for i in range(N)))for j in range(N)]
relations=[]
for j in range(2,100):relations.append(('CR2',comm([j],[1,j,1])))
for j,k in combinations(range(2,100),2):
 if (j-2)//2==(k-2)//2:continue
 relations.append(('CR3',comm([j],[-1,k,1])))
for h in range(g):
 a,b=2+2*h,3+2*h;relations.append(('SCR',[1,b,1,a,1,-b,-1,-a]))
assert len(relations)==4851
rows=[];count=Counter()
for kind,w in relations:
 prefix=one;fox=[];bar=[]
 for letter in w:
  G=gens[abs(letter)-1];s=G if letter>0 else inv(G)
  # compare the relator path to normalized inhomogeneous bar chains.
  if prefix!=one and s!=one:bar.append([1,sparse(one),sparse(prefix),sparse(s)])
  if letter>0:fox.append([abs(letter)-1,sparse(prefix),1])
  else:
   prefix_minus=mul(prefix,s);fox.append([abs(letter)-1,sparse(prefix_minus),-1])
   bar.append([-1,sparse(prefix_minus),sparse(G),sparse(s)])
  prefix=mul(prefix,s)
 assert prefix==one
 # Exact Fox d1d2=0 on a changed regular coefficient label. Sparse cancellation.
 base=(7,tuple((i%5)-2 for i in range(N)));boundary=defaultdict(int)
 def unsparse(z):
  v=[0]*N
  for i,x in z[1]:v[i]=x
  return z[0],tuple(v)
 for j,c,sg in fox:
  c=unsparse(c);boundary[mul(mul(c,gens[j]),base)]+=sg;boundary[mul(c,base)]-=sg
 assert all(v==0 for v in boundary.values())
 rows.append(dict(family=kind,word=w,Fox=fox,bar2=bar));count[kind]+=1
# Hostiles retain actual handle classes and change only coefficient orientation or sigma.
a,b=gens[1],gens[2]
def evalword(w,gg,m):
 z=one
 for l in w:z=m(z,gg[abs(l)-1]if l>0 else inv(gg[abs(l)-1]))
 return z
def reversedcup(a,b):return a[0]+b[0]-pairing(a[1],b[1]),tuple(x+y for x,y in zip(a[1],b[1]))
w=[1,3,1,2,1,-3,-1,-2];badcup=evalword(w,gens,reversedcup);gg=gens[:];gg[0]=one;badsigma=evalword(w,gg,mul);assert badcup[0]==4 and badsigma[0]==-2
payload=dict(schema='Theory422NSFullB2ChainData-v1',symplectic_basis_to_original98=T,generator_order='sigma,alpha1,beta1,...,alpha49,beta49; standard handle ordering',rows=rows)
(D/'ns-full-braid-chains-v1.json.gz').write_bytes(gzip.compress(json.dumps(payload,separators=(',',':')).encode(),mtime=0))
out=dict(schema='Theory422NSFullB2Comparison-v1',status='PASS-COMPLETE-PRESENTATION-2-SKELETON',automatic_promotions=0,root_adjudicated=False,source='2401.04477v3 relation(1), Proposition1; explicit inverse convention retained.',receiver='B2 of disk-punctured actual genus49 surface; abstract source generators carry the retained98homology labels via saved unimodularT.',generator_count=99,relation_count=len(rows),relation_counts=dict(count),empty_families=['BR1,BR2: only one sigma','CR1: no i>1','boundary gamma: m=1'],all4851Fox_boundaries_vanish=True,bar_formula='sum[prefix|letter]−sum_inverse prefix*g^-1[g|g^-1]',changed_regular_label={'central':7,'coordinates':'i%5−2'},hostile_wrong_cup_central_error=badcup[0],hostile_omitted_sigma_central_error=badsigma[0],variance='Words use source written multiplication with right-to-left loop composition; algebraic left Fox chains. The right-cover tensor convention requires group inversion; no variance change is hidden.',proof='AllCR2 have zero alternating self-pairing. AllCR3 pair distinct nonpartner handles, hence zero cup. All49SCR retain aJb=1 and sigma central1. Thus every defining relator maps toidentity inHeis(Z,J), and Fox telescoping givesd1d2=0 onallrelations. The normalized bar2 inverse correction gives explicit comparison ofthe complete presentation2skeleton. This extends49SCRcells by4802new cells; inherited49notnew mathematical credit.',remaining='Actual geometric loop/tether realization ofthe abstract symplecticgenerators, higherbraidcells/syzygies, BorelMoorechaincompression/homology, originalV/K/L/16sign/84/175comparisons and periodintegrals remain. Presentation2skeletonisnotasphericalbyassertion; fullrank98Heis isnot3Dnilmanifold.',new_relation_count=4802,root_forms='Current root49formcandidate canpaironlyaftertheactualorientedloopandanalyticintegrationproducer, notbyhomologydimensionmatch.')
(D/'ns-full-braid-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',dict(count),'total',len(rows),'new',4802)
