from pathlib import Path
from functools import lru_cache
import json
import sympy as S
D=Path(__file__).resolve().parent
old=json.loads(Path('campaign-code/theory378/review-integral/repair/receipt-v1.json').read_text());prior=json.loads(Path('campaign-code/theory379/integral-history/heisenberg-degree3-v1.json').read_text())
def dec(z):return{tuple(t['word']):S.Rational(t['coefficient'])for t in z}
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
def var(s):return{(s,):S.Integer(1)}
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
gens=['A','B','C','D','T','x','y'];wt={k:3 for k in'ABCD'};wt.update(T=4,x=1,y=1)
def words(total,prefix=()):
 if total==0:yield prefix
 for a in gens:
  if wt[a]<=total:yield from words(total-wt[a],prefix+(a,))
faces=[{g:dec(p)for g,p in f.items()}for f in old['faces']['2']];rows=[];cycles=[]
for weight in range(1,8):
 ws=[w for w in words(weight)if lyndon(w)];bs=[basis(w)for w in ws];images=[[sub(p,f)for f in faces]for p in bs];labels=sorted({(i,w)for im in images for i,p in enumerate(im)for w in p});M=S.Matrix([[im[i].get(w,0)for im in images]for i,w in labels]);ker=M.nullspace();print(weight,len(ws),len(ker),flush=True);rows.append(dict(weight=weight,lie_dimension=len(ws),joint_face_kernel_dimension=len(ker),exact_rank=M.rank()))
 if weight==7:
  for v in ker:
   z={}
   for a,p in zip(v,bs):z=add(z,p,a)
   assert z and all(not sub(z,f)for f in faces);cycles.append(z)
assert len(cycles)==6 and all(r['joint_face_kernel_dimension']==0 for r in rows[:-1])
W=dec(prior['W']);monomials=sorted(set(W)|set().union(*(set(z)for z in cycles)));mat=S.Matrix([[z.get(w,0)for z in cycles]for w in monomials]);coords=mat.solve_right(S.Matrix([W.get(w,0)for w in monomials]))if hasattr(mat,'solve_right')else mat.gauss_jordan_solve(S.Matrix([W.get(w,0)for w in monomials]))[0]
# Retain U0=W exactly, then choose five independent complementary cycles.
selected=[W];vectors=S.Matrix([W.get(w,0)for w in monomials])
for z in cycles:
 column=S.Matrix([z.get(w,0)for w in monomials]);new=vectors.row_join(column)
 if new.rank()>vectors.rank():selected.append(z);vectors=new
assert len(selected)==6 and vectors.rank()==6
D3=[{g:dec(p)for g,p in f.items()}for f in prior['degree3_faces']];G3=[g for g in prior['degree3_generators']if g!='U']+[f'U{i}'for i in range(6)]
for f in D3:f.pop('U')
for i,z in enumerate(selected):
 for j in range(4):D3[j][f'U{i}']=z if j==0 else{}
checks=[]
for g in G3:
 for j in range(4):
  for i in range(j):
   assert sub(D3[j][g],faces[i])==sub(D3[i][g],faces[j-1]);checks.append([g,i,j])
def enc(p):return[dict(word=list(w),coefficient=str(a))for w,a in sorted(p.items())]
out=dict(schema='Theory380HeisenbergAllWeightSevenFillers-v1',coefficient_ring='Q',completion='positive weighted completion; all displayed substitutions continuous weight-preserving',kernel_rows=rows,degree2_generators=gens,degree2_faces=[{g:enc(z)for g,z in f.items()}for f in faces],degree3_generators=G3,degree3_faces=[{g:enc(z)for g,z in f.items()}for f in D3],cycles=[enc(z)for z in selected],retained_old_U_is_U0=True,new_generator_count=5,basis_rank=6,face_identity_count=len(checks),degree2_degeneracies_unchanged=prior['degree2_degeneracies'],interval_degree3_labels=['0000','0001','0011','0111','1111'],both_endpoint_copies=True,normalized_H2_weight_le7_zero=True,all_weights_H2_zero=False,full_resolution=False,integral_saturation=False,automatic_promotions=0)
(D/'heisenberg-all-weight7-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('six fillers',len(checks))
