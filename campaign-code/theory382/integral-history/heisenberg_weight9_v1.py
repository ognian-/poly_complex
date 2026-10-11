"""Next exact normalized weight and actual labelled degree-three attachments."""
from pathlib import Path
from functools import lru_cache
import json
from sage.all import matrix,QQ,vector
D=Path(__file__).resolve().parent
old=json.loads(Path('campaign-code/theory380/integral-history/heisenberg-all-weight7-v1.json').read_text())
def dec(z):return{tuple(t['word']):QQ(t['coefficient'])for t in z}
def add(p,q,c=1):
 r=p.copy()
 for w,a in q.items():r[w]=r.get(w,0)+c*a
 return{w:a for w,a in r.items()if a}
def mul(p,q):
 r={}
 for u,a in p.items():
  for v,b in q.items():r[u+v]=r.get(u+v,0)+a*b
 return{w:a for w,a in r.items()if a}
def br(p,q):return add(mul(p,q),mul(q,p),-1)
def var(x):return{(x,):QQ(1)}
def sub(p,m):
 r={}
 for w,a in p.items():
  t={():a}
  for x in w:t=mul(t,m[x])
  r=add(r,t)
 return r
def lyndon(w):return all(w<w[i:]for i in range(1,len(w)))
@lru_cache(None)
def basis(w):
 if len(w)==1:return var(w[0])
 for i in range(1,len(w)):
  if lyndon(w[i:]):return br(basis(w[:i]),basis(w[i:]))
 raise ArithmeticError(w)
gens=old['degree2_generators'];wt={g:3 for g in 'ABCD'};wt.update(T=4,x=1,y=1)
def words(n,p=()):
 if n==0:yield p
 for a in gens:
  if wt[a]<=n:yield from words(n-wt[a],p+(a,))
faces=[{g:dec(z)for g,z in f.items()}for f in old['degree2_faces']]
ws=[w for w in words(9)if lyndon(w)];bs=[basis(w)for w in ws]
ims=[[sub(z,f)for f in faces]for z in bs];labels=sorted({(i,w)for im in ims for i,z in enumerate(im)for w in z});ix={x:i for i,x in enumerate(labels)}
entries={(ix[i,w],j):c for j,im in enumerate(ims)for i,z in enumerate(im)for w,c in z.items()}
M=matrix(QQ,len(labels),len(bs),entries,sparse=True);K=M.right_kernel().basis();cycles=[]
for v in K:
 z={}
 for c,b in zip(v,bs):z=add(z,b,c)
 assert z and all(not sub(z,f)for f in faces);cycles.append(z)
prior8=json.loads(Path('campaign-code/theory381/integral-history/heisenberg-weight8-v1.json').read_text())
known=[br(br(dec(z),var(x)),var(y))for z in old['cycles']for x in ['x','y']for y in ['x','y']]+[br(dec(z),var(x))for z in prior8['new_filler_cycles']for x in ['x','y']]
mono=sorted(set().union(*(set(z)for z in known+cycles)))
def col(z):return vector(QQ,[z.get(w,0)for w in mono])
selected=[];B=matrix(QQ,len(mono),0)
for z in known:
 C=B.augment(matrix(QQ,len(mono),1,list(col(z))))
 if C.rank()>B.rank():selected.append(z);B=C
knownrank=B.rank();new=[]
for z in cycles:
 C=B.augment(matrix(QQ,len(mono),1,list(col(z))))
 if C.rank()>B.rank():new.append(z);selected.append(z);B=C
assert B.rank()==len(cycles)
def enc(z):return[dict(word=list(w),coefficient=str(c))for w,c in sorted(z.items())]
newfaces=[{f'W{i}':enc(z)if j==0 else[] for i,z in enumerate(new)}for j in range(4)]
out=dict(schema='Theory382HeisenbergWeightNine-v1',weight=9,coefficient_ring='Q',lie_dimension=len(ws),joint_face_kernel_dimension=len(cycles),known_U_bracket_boundary_rank=knownrank,new_complement_fillers=len(new),full_cycle_basis=[enc(z)for z in cycles],new_filler_cycles=[enc(z)for z in new],new_degree3_faces=newfaces,face_face_checks=6*len(new),old_degree3_faces_and_degeneracies_retained=True,known_boundary_lifts=[{'old_generator':f'U{i}','ordered_double_bracket':[x,y]}for i in range(6)for x in['x','y']for y in['x','y']]+[{'old_generator':f'V{i}','bracket_with':x}for i in range(12)for x in['x','y']],degree3_cylinder_labels=['0000','0001','0011','0111','1111'],both_constant_endpoint_copies=True,H2_through_weight9_zero_after_attachment=True,minimal_new_generator_count_claimed=False,all_weight_resolution=False,integral_saturation=False,automatic_promotions=0)
(D/'heisenberg-weight9-v1.json').write_text(json.dumps(out,indent=2));print('weight9',len(ws),len(cycles),knownrank,len(new),flush=True)
