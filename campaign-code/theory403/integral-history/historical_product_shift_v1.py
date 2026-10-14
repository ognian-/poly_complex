from pathlib import Path
from collections import Counter
import json,gzip,hashlib
D=Path(__file__).parent;src=Path('campaign-code/theory367/higher-history/general5-actual-232-chain-v1.json');z=json.load(open(src))
def can(vs):
 # Circle endpoints0 and1 give the same constant geometric map. Nonconstant lifted paths retained.
 if len({v[-1]for v in vs})==1:vs=tuple(v[:-1]+(0,)for v in vs)
 return tuple(vs)
def tidy(c):return Counter({k:v for k,v in c.items()if v})
def bd(c):
 out=Counter()
 for vs,a in c.items():
  for j in range(len(vs)):out[can(vs[:j]+vs[j+1:])]+=a*(-1)**j
 return tidy(out)
def prodloop(c):
 out=Counter()
 for vs,a in c.items():
  n=len(vs)-1
  for j in range(n+1):
   path=tuple(v+(0,)for v in vs[:j+1])+tuple(v+(1,)for v in vs[j:]);out[can(path)]+=a*(-1)**(n-j)
 return tidy(out)
G=Counter()
for row in z['actual_chain']:
 ff=row['factor_affine_vertex_values'];vs=tuple(tuple(tuple(v[k]for k in['u','exponent','phase'])for v in pair)for pair in zip(*ff));G[vs]+=row['coefficient']
G=tidy(G);Z=Counter()
for vs,a in G.items():
 for j in range(len(vs)):Z[vs[:j]+vs[j+1:]]+=a*(-1)**j
Z=tidy(Z);PG=prodloop(G);PZ=prodloop(Z);assert bd(PG)==PZ and not bd(PZ)
out={'schema':'Theory403ActualHistoricalProductShift-v1','source':{'path':str(src),'sha256':hashlib.sha256(src.read_bytes()).hexdigest()},'source_actual_5chain_terms':len(G),'new_actual_6chain_terms':len(PG),'new_boundary_5chain_terms':len(PZ),'degree_shift':1,'actual_geometric_target':'RetainedhistoricalP1/rulingcarrier productthecompactellipticEof originalE²;loopa:[0,1]→E,t↦tmod(Z+tauZ).','chain_formula':'EZ(G5 tensor a1), withexplicitsigned(5,1)shuffles;boundary=EZ(Z4 tensor a1). Allnonconstantcircletacksretaineddespiteequalendpoints.','actual_6chain':[{'coefficient':a,'vertices':vs}for vs,a in sorted(PG.items())],'actual_5boundary':[{'coefficient':a,'vertices':vs}for vs,a in sorted(PZ.items())],'ruling_class':'Externalproduct [P1]×a1isnonzerointegralH3byKunneth; pairingwiththedualelliptic1classrecovers[P1]. Thisavoids thepi2(K)=0obstruction bydeclaringadifferentgeometricproductandashift.','remaining':'NotamapbacktooriginalcompletedK,notadegree-preservingoriginalG5transport,andnotanalgebraiccycleclass: a1isareal1cycle. Nativehistory/state/physicalclockandhigheroperationcompatibilityremain.','automatic_promotions':0}
(D/'historical-product-shift-v1.json.gz').write_bytes(gzip.compress((json.dumps(out,sort_keys=True)+'\n').encode(),mtime=0));print('PASSactualhistoricalEZshift',len(G),len(PG),len(PZ))
