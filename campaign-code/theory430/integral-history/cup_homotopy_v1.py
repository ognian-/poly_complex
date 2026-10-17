"""A2 multiplicative homotopy on the actual rational history-chain endomorphism."""
from sage.all import *
from pathlib import Path
from itertools import combinations
import json,gzip,sys
D=Path(__file__).resolve().parent;R=D.parents[2];sys.path.insert(0,str(R/'apoly'));import theory348_integral as C
counts=C.CELL_COUNTS[:4]
def decode(m):return matrix(QQ,m['rows'],m['cols'],{(i,j):QQ(x)for i,j,x in m['entries']},sparse=True)
bounds={k:matrix(QQ,counts[k-1],counts[k],{(i,j):v for j,col in enumerate(C.boundary_columns(k))for i,v in col.items()},sparse=True)for k in[1,2,3]}
def z(k):return zero_vector(QQ,counts[k] if 0<=k<=3 else 0)
def delta(k,a):return bounds[k+1].T*a if 0<=k<3 else z(k+1)
def cup(p,a,q,b):
 if p<0 or q<0 or p+q>3:return z(p+q)
 out=z(p+q)
 for ad in range(len(out)):
  v,axes=C.decode_cell(p+q,ad)
  for aa in combinations(axes,p):
   bb=tuple(x for x in axes if x not in aa);vv=tuple((v[i]+int(i in aa))%3 for i in range(4));sg=(-1)**sum(y<x for x in aa for y in bb)
   out[ad]+=sg*a[C.cell_address(v,aa)]*b[C.cell_address(vv,bb)]
 return out
rows=[]
for case in [0,1]:
 data=json.loads(gzip.decompress((R/f'campaign-code/theory429/integral-history/coupling-chain-{case}-matrices-v1.json.gz').read_bytes()));F={0:decode(data['F0']).T,1:decode(data['F1']).T,2:identity_matrix(QQ,486),3:identity_matrix(QQ,324)};hh=decode(data['H0']).T
 def ff(k,a):return F[k]*a if k in F else z(k)
 def h(k,a):return hh*a if k==1 else z(k-1)
 def B(p,a,q,b):return cup(p-1,h(p,a),q,ff(q,b))+(-1)**p*cup(p,a,q-1,h(q,b))-h(p+q,cup(p,a,q,b))
 # Exact chain-homotopy matrices are input to this new multiplicative construction.
 assert F[0]-identity_matrix(QQ,81)==hh*bounds[1].T and F[1]-identity_matrix(QQ,324)==bounds[1].T*hh
 checks=[]
 for p in range(4):
  for q in range(4-p):
   for seed in [1,2,5]:
    a=vector(QQ,[((i+seed)*(seed+3)%11-5)/QQ(seed+1)for i in range(counts[p])]);b=vector(QQ,[((i+2*seed)*(seed+1)%13-6)/QQ(seed+2)for i in range(counts[q])]);defect=cup(p,ff(p,a),q,ff(q,b))-ff(p+q,cup(p,a,q,b));correction=delta(p+q-1,B(p,a,q,b))+B(p+1,delta(p,a),q,b)+(-1)**p*B(p,a,q+1,delta(q,b));assert defect==correction
    checks.append(dict(p=p,q=q,seed=seed,defect_nonzero=bool(defect),correction_nonzero=bool(correction),identity=True))
 # Explicit nonmultiplicative vertex indicator remains, but exact B applied to its differential repairs it.
 i=next(j for j in range(81)if any(0<x<1 for x in F[0].row(j)));j=next(jj for jj,x in enumerate(F[0].row(i))if 0<x<1);a=z(0);a[j]=1;defect=cup(0,ff(0,a),0,ff(0,a))-ff(0,cup(0,a,0,a));assert defect[i]!=0
 rows.append(dict(case=case,checks=checks,strict_vertex_cup_failure=dict(source=i,target=j,defect=str(defect[i])),highest_original_degree3_fixed=True,actual_cup_formula='Tensor interval Alexander-Whitney cup on every original cell',identity='delta B(a,b)+B(delta a,b)+(-1)^p B(a,delta b)=F(a)cup F(b)-F(a cup b)',B='h(a)cup F(b)+(-1)^p a cup h(b)-h(a cup b)',coefficient_guard='QQ; original H0 denominators and negative edges retained'))
out=dict(schema='Theory430ProbabilityCupHomotopy-v1',status='PASS',rows=rows,exact_probe_identities=sum(len(r['checks'])for r in rows),written_universal_proof='Hom differential applied to h*m(F,id) tensor homotopy gives the defect identically for all cochains; probes are witnesses, not an exhaustive tensor theorem.',guard='A2 multiplicative homotopy only; higher A-infinity coherence, positive/integral map, metric compatibility and combined native physical clock remain. Does not identify signed PBW or original arithmetic diagonal.',automatic_promotions=0);(D/'cup-homotopy-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS cuphomotopy',out['exact_probe_identities'],flush=True)
