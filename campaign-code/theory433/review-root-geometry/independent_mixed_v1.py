from sage.all import *
from pathlib import Path
from functools import lru_cache
import json,gzip,time
D=Path(__file__).resolve().parent;ROOT=D.parents[2];G=D.parent/'geometry';start=time.time()
P=PolynomialRing(QQ,'z');F=NumberField(P.gen()**2+P.gen()+1,'z');P=PolynomialRing(F,'c');K=F.extension(P.gen()**3-3,'c')
@lru_cache(None)
def coeff(s):return K(s)
with gzip.open(G/'mixed-remaining127-exact-kernels-v1.jsonl.gz','rt')as f:new=[json.loads(s)for s in f]
needed={label[0]for r in new for label in r['column_labels']};old={}
with gzip.open(ROOT/'campaign-code/theory423/geometry/mixed-degree5-exact-kernel-v2.jsonl.gz','rt')as f:
 for line in f:
  r=json.loads(line)
  if r['block']in needed:old[r['block']]=r
results=[]
for r in new:
 labels=r['column_labels'];keys=[(k[0],tuple(k[1]))for k in r['row_labels']];ki={k:i for i,k in enumerate(keys)};actual=[]
 for block,ri,v in labels:
  col={}
  for term in old[block]['kernel_basis'][ri]:
   k=(term['relation_index'],tuple(sorted([v,term['multiplier_variable']])));col[ki[k]]=col.get(ki[k],K(0))+coeff(term['coefficient'])
  actual.append({k:a for k,a in col.items()if a})
 rs=list(map(coeff,r['row_scalars']));cs=list(map(coeff,r['column_scalars']));nn=[{i:coeff(s)for i,s in v}for v in r['normalized_columns']]
 assert all({i:a*cs[j]/rs[i]for i,a in col.items()}==nn[j]for j,col in enumerate(actual))
 basis=r['normalized_kernel_basis'];latest=[]
 for w in basis:
  assert w[-1][1]=='1';latest.append(w[-1][0])
 assert len(set(latest))==len(basis)==190
 samples=[0,95,189]
 for ind in samples:
  result={}
  for j,s in basis[ind]:
   val=coeff(s)*cs[j]
   for i,a in actual[j].items():result[i]=result.get(i,K(0))+val*a
  assert not any(result.values())
 # A direct small finite-field lower bound complements the exact witness checks.
 kk=GF(103);zz=kk(46);cc=next(x for x in kk if x**3==3)
 def red(a):return sum(kk(QQ(d))*zz**j*cc**i for i,b in enumerate(a.list())for j,d in enumerate(F(b).list()))
 MM=matrix(kk,len(keys),len(labels),{(i,j):red(a)for j,col in enumerate(actual)for i,a in col.items()},sparse=True)
 rank=MM.rank();assert rank==986
 # Build an independent gauge and exhibit a nonrational closed-cycle gain.
 adj={i:[]for i in range(len(keys))}
 for j,col in enumerate(actual):
  for i,a in col.items():adj[i].append((j,a))
 rs2={};cs2={0:K(1)};todo=[('c',0)];gain=None
 while todo and gain is None:
  typ,j=todo.pop()
  if typ=='c':
   for i,a in actual[j].items():
    if i not in rs2:rs2[i]=a*cs2[j];todo.append(('r',i))
    else:
     val=a*cs2[j]/rs2[i]
     try:QQ(val)
     except (TypeError,ValueError):gain=val;break
  else:
   for l,a in adj[j]:
    if l not in cs2:cs2[l]=rs2[j]/a;todo.append(('c',l))
    else:
     val=a*cs2[l]/rs2[j]
     try:QQ(val)
     except(TypeError,ValueError):gain=val;break
 assert gain is not None
 results.append(dict(component=r['component'],columns=len(labels),all_original_column_gauges_verified=True,independent_latest_columns=len(latest),exact_original_witness_samples=samples,mod103_rank=rank,independent_nonrational_cycle_gain=str(gain)))
 print(results[-1],time.time()-start,flush=True)
allg=json.loads((G/'mixed-partial-and-field-output-v1.json').read_text());assert len(allg['all127_field_probes'])==127 and all(x['has_nonrational_cycle']for x in allg['all127_field_probes'])
out=dict(status='BOUNDED-INDEPENDENT-MIXED-REVIEW',components=results,all127_probe_script_reviewed=True,all127_gains_independently_reexecuted=False,all380_witnesses_independently_multiplied=False,scope='All actual entries and gauge identities of components1,2 reconstructed from degree5 source; six exact original witness multiplications, all latest-column supports, two independent mod103 rank lowerbounds and two independent diagonal obstructions. Full380 multiplication remains author execution.',remaining_full_components=125,seconds=time.time()-start,automatic_promotions=0)
(D/'independent-mixed-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
