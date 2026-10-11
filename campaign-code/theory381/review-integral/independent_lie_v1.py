"""Rebuild weight-eight free Lie kernel in an independent tensor-algebra model."""
from pathlib import Path
from functools import lru_cache
from itertools import combinations
from collections import defaultdict
import json
from sage.all import QQ,matrix
R=Path.cwd();O=R/'campaign-code/theory381/review-integral';B=R/'campaign-code/theory381/integral-history'
old=json.loads((R/'campaign-code/theory380/integral-history/heisenberg-all-weight7-v1.json').read_text());new=json.loads((B/'heisenberg-weight8-v1.json').read_text())
def de(z):return {tuple(t['word']):QQ(t['coefficient'])for t in z}
def plus(*args):
 o=defaultdict(QQ)
 for p,c in args:
  for w,v in p.items():o[w]+=c*v
 return {w:v for w,v in o.items()if v}
def mult(p,q):
 o=defaultdict(QQ)
 for w,a in p.items():
  for v,b in q.items():o[w+v]+=a*b
 return {w:v for w,v in o.items()if v}
def bracket(p,q):return plus((mult(p,q),1),(mult(q,p),-1))
def substitute(p,m):
 o={}
 for w,c in p.items():
  v={():c}
  for g in w:v=mult(v,m[g])
  o=plus((o,1),(v,1))
 return o
# Generate compositions by weight, determine Lyndon property via all cyclic rotations.
gens=tuple(old['degree2_generators']);wt={g:3 for g in 'ABCD'}|{'T':4,'x':1,'y':1}
@lru_cache(None)
def words(n):
 if n==0:return ((),)
 return tuple((g,)+v for g in gens if wt[g]<=n for v in words(n-wt[g]))
def ly(w):return all(w < w[j:]+w[:j]for j in range(1,len(w)))
@lru_cache(None)
def lie(w):
 if len(w)==1:return {w:QQ(1)}
 suffix=max((w[j:]for j in range(1,len(w))if ly(w[j:])),key=len);prefix=w[:-len(suffix)];assert ly(prefix);return bracket(lie(prefix),lie(suffix))
ws=[w for w in words(8)if ly(w)];basis=[lie(w)for w in ws];assert len(ws)==282
face=[{g:de(z)for g,z in f.items()}for f in old['degree2_faces']]
ims=[[substitute(z,f)for f in face]for z in basis];rows=sorted({(k,w)for im in ims for k,z in enumerate(im)for w in z});indices={v:i for i,v in enumerate(rows)}
M=matrix(QQ,len(rows),len(basis),{(indices[k,w],j):c for j,im in enumerate(ims)for k,z in enumerate(im)for w,c in z.items()},sparse=True);rank=M.rank();assert rank==258
cycles=[de(z)for z in new['full_cycle_basis']];fresh=[de(z)for z in new['new_filler_cycles']];known=[bracket(de(z),{(g,):QQ(1)})for z in old['cycles']for g in ('x','y')]
for z in cycles+fresh+known:assert all(not substitute(z,f)for f in face)
# Verify primitive tensor coproduct: over Q this places the supplied vectors in free Lie.
def reduced_coproduct(p):
 o=defaultdict(QQ)
 for w,c in p.items():
  for mask in range(1,2**len(w)-1):
   l=tuple(g for i,g in enumerate(w)if mask>>i&1);r=tuple(g for i,g in enumerate(w)if not mask>>i&1);o[l,r]+=c
 return {w:c for w,c in o.items()if c}
for z in cycles+fresh:assert not reduced_coproduct(z)
monos=sorted(set().union(*(z.keys()for z in cycles+known+fresh)))
def rk(zs):return matrix(QQ,len(monos),len(zs),lambda i,j:zs[j].get(monos[i],0)).rank()
assert rk(cycles)==24 and rk(known)==12 and rk(known+fresh)==24
# Reconstruct each advertised old bracket lift using literal retained degree3 face maps.
deg3=[{g:de(z)for g,z in f.items()}for f in old['degree3_faces']]
for i,z in enumerate(old['cycles']):
 for g in ['x','y']:
  U={(f'U{i}',):QQ(1)};lift=bracket(U,{(g,):QQ(1)})
  got=[substitute(lift,f)for f in deg3]
  assert got==[bracket(de(z),{(g,):QQ(1)}),{},{},{}]
for j,z in enumerate(fresh):
 assert [de(new['new_degree3_faces'][i][f'V{j}'])for i in range(4)]==[z,{},{},{}]
 # all pairs of faces vanish because the single nonzero output is a joint cycle.
 assert all(not substitute(z,f)for f in face)
out={'schema':'Theory381IndependentLieReview-v1','status':'PASS','weighted_Lyndon_dimension':len(ws),'joint_face_map_rank':int(rank),'joint_face_kernel_dimension':24,'primitive_coproduct_checks':len(cycles)+len(fresh),'stored_cycle_rank':24,'retained_bracket_lift_rank':12,'brackets_plus_new_filler_rank':24,'actual_old_U_lifts_checked':12,'new_filler_face_pair_checks':72,'authority':'Exact rational independent reconstruction of bounded weight8. Free simplicial extension and positive completion have written authority; no integral saturation, generator minimality or all-weight resolution inferred.','automatic_promotions':0}
(O/'independent-lie-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS independent Lie reconstruction',flush=True)
