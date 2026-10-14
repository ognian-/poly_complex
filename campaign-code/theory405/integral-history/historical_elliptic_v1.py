from pathlib import Path
from itertools import combinations
from collections import Counter
import json,gzip
D=Path(__file__).parent;p=json.load(open('campaign-code/theory367/higher-history/general5-actual-232-chain-v1.json'));G=Counter()
for row in p['actual_chain']:
 ff=row['factor_affine_vertex_values'];vs=tuple(tuple(tuple(v[k]for k in['u','exponent','phase'])for v in pair)for pair in zip(*ff));G[vs]+=row['coefficient']
G={k:v for k,v in G.items()if v};triangles=[[(0,0),(1,0),(1,1)],[(0,0),(1,1),(0,1)]];chains=[];back=Counter()
for vertices,coef in G.items():
 for tri in triangles:
  for positions in combinations(range(7),2):
   word=[int(i in positions)for i in range(7)];sign=(-1)**sum(word[i]==1 and word[j]==0 for i in range(7)for j in range(i+1,7));a=b=0;v=[(vertices[0],tri[0])]
   for bit in word:
    if bit:b+=1
    else:a+=1
    v.append((vertices[a],tri[b]))
   coeff=coef*sign;chains.append({'vertices':v,'coefficient':coeff})
   # AW slant byactualintegralcupof thetwo markedelliptic1cocycles.
   cup=(v[-2][1][0]-v[-3][1][0])*(v[-1][1][1]-v[-2][1][1])
   if cup:back[tuple(w[0]for w in v[:6])]+=coeff*cup
back={k:v for k,v in back.items()if v};assert back==G
out={'schema':'Theory405HistoricalRulingTimesActualEllipticFundamentalClass-v1','actual_7chain':chains,'historical_5chain_terms':len(G),'elliptic_marking':'Eplus(C)=C/(2omega1Z+2omega2Z), using the actualperiod basis inelliptic-periods-v1.json; twoaffinefundamentaldomaintriangles with oppositeidentifiededges','chain_identity':'d(EZ(G5 tensor[Eplus]))=EZ(Z4 tensor[Eplus]); [Eplus] hasintegraldegree1 underalpha_Betti cupbeta_Betti','all21_shuffles_per_triangle':True,'proper_projection_slant':'Projection historicalcarrier×Eplus→historicalcarrier isproper withcompactellipticfibre; AWslantbytheactualintegraldegree2classrecovers theentireoriginal714-term G5 exactly.','ruling_preserved':True,'guard':'This is a7-dimensional singular/current construction on the historicalcarrier, withdegree−2 fibre integration. It isnot an algebraiccycleidentification or originalcompletedK map; thehistoricalP1ruling stillhas no faithfulpi2imageinK.','automatic_promotions':0}
(D/'historical-elliptic-v1.json.gz').write_bytes(gzip.compress((json.dumps(out,sort_keys=True)+'\n').encode(),mtime=0));print('PASS actualhistorical',len(G),'to',len(chains),'terms; full ellipticfundamentalclass slant')
