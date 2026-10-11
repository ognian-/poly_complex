from pathlib import Path
from functools import lru_cache
from itertools import product
import json
import sympy as S
D=Path(__file__).resolve().parent
old=json.loads(Path('campaign-code/theory378/review-integral/repair/receipt-v1.json').read_text())
def dec(z):return{tuple(t['word']):t['coefficient']for t in z}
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
def sub(p,m):
 r={}
 for w,a in p.items():
  t={():a}
  for x in w:t=mul(t,m[x])
  r=add(r,t)
 return r
def var(s):return{(s,):1}
def lyndon(w):return all(w<w[i:]for i in range(1,len(w)))
@lru_cache(None)
def basis(w):
 if len(w)==1:return var(w[0])
 for i in range(1,len(w)):
  if lyndon(w[i:]):return br(basis(w[:i]),basis(w[i:]))
 raise AssertionError(w)
gens=['A','B','C','D','T','x','y'];wt={k:3 for k in 'ABCD'};wt.update(T=4,x=1,y=1)
faces=[{g:dec(p)for g,p in f.items()}for f in old['faces']['2']]
def words(total,prefix=()):
 if total==0:yield prefix
 for a in gens:
  if wt[a]<=total:yield from words(total-wt[a],prefix+(a,))
rows=[];chosen=None
for weight in [4,5,6,7]:
 ws=[w for w in words(weight)if lyndon(w)];bs=[basis(w)for w in ws];images=[[sub(p,f)for f in faces]for p in bs];labels=sorted({(i,w)for im in images for i,p in enumerate(im)for w in p});M=S.Matrix([[im[i].get(w,0)for im in images]for i,w in labels]);ker=M.nullspace();rows.append(dict(weight=weight,lie_dimension=len(ws),simultaneous_face_kernel_dimension=len(ker)));print(rows[-1],flush=True)
 if ker and chosen is None:
  v=min(ker,key=lambda v:sum(bool(x)for x in v));W={}
  for p,a in zip(bs,v):W=add(W,p,int(a)) if a.q==1 else add(W,p,a)
  assert W and all(not sub(W,f)for f in faces)
  chosen=dict(weight=weight,lyndon_terms=[dict(word=list(w),coefficient=str(a))for w,a in zip(ws,v)if a],associative_terms=[dict(word=list(w),coefficient=str(a))for w,a in sorted(W.items())])
  break
assert chosen
(D/'heisenberg-next-kernel-v1.json').write_text(json.dumps(dict(schema='Theory379HeisenbergNextMooreCycle-v1',rows=rows,cycle=chosen,all_three_faces_zero=True,automatic_promotions=0),indent=2)+'\n');print(chosen['lyndon_terms'])
# A structural formula identifies this cycle without relying on basis enumeration.
x,y=var('x'),var('y');A,B,C,E,T=map(var,['A','B','C','D','T']);Q=add(T,add(br(add(A,B,-1),y),br(add(C,E,-1),x),-1));W=br(A,Q)
assert all(not sub(W,f)for f in faces)
assert W=={tuple(z['word']):S.Rational(z['coefficient'])for z in chosen['associative_terms']}
d={int(n):[{g:dec(p)for g,p in m.items()}for m in fs]for n,fs in old['faces'].items()};sg={int(n):[{g:dec(p)for g,p in m.items()}for m in fs]for n,fs in old['degeneracies'].items()}
g={int(n):v for n,v in old['generators'].items()};g[3]=['x','y']+[z+str(i)for z in['R','S']for i in[1,2,3]]+['T0','T1','T2','U'];d[3]=[{z:var(z)for z in['x','y']}for _ in range(4)]
for z in['R','S']:
 for cut in[1,2,3]:
  labels=[0]*cut+[1]*(4-cut)
  for i in range(4):
   ls=labels[:i]+labels[i+1:]
   if ls==[1]*3:p=d[1][0][z]
   elif ls==[0]*3:p={}
   else:p=var(('A'if z=='R'else'C')if ls==[0,0,1]else('B'if z=='R'else'D'))
   d[3][i][z+str(cut)]=p
for i in range(3):
 for j in range(4):
  p=var('T')if j in[i,i+1]else sub(d[2][j if j<i else j-1]['T'],sg[1][i-1 if j<i else i])
  d[3][j]['T'+str(i)]=p
for i in range(4):d[3][i]['U']=W if i==0 else{}
sg[2]=[]
for i in range(3):
 m={'x':x,'y':y,'T':var('T'+str(i))}
 for z,oldz,cut in[('R','A',2),('R','B',1),('S','C',2),('S','D',1)]:
  ls=[0]*cut+[1]*(3-cut);ls=ls[:i]+[ls[i]]+ls[i:];m[oldz]=var(z+str(ls.count(0)))
 sg[2].append(m)
checks=[]
def check(name,a,b):assert a==b,name;checks.append(name)
for z in g[3]:
 for j in range(4):
  for i in range(j):check(f'face {i},{j} on {z}',sub(d[3][j][z],d[2][i]),sub(d[3][i][z],d[2][j-1]))
for z in g[2]:
 for j in range(3):
  for i in range(4):
   a=sub(sg[2][j][z],d[3][i]);b=var(z)if i in[j,j+1]else sub(d[2][i if i<j else i-1][z],sg[1][j-1 if i<j else j]);check(f'face-deg {i},{j} on {z}',a,b)
for z in g[1]:
 for j in range(2):
  for i in range(j+1):check(f'deg {i},{j} on {z}',sub(sg[1][j][z],sg[2][i]),sub(sg[1][i][z],sg[2][j+1]))
def encp(p):return[dict(word=list(w),coefficient=str(a))for w,a in sorted(p.items())]
out=dict(schema='Theory379HeisenbergDegreeThreeMatching-v1',normalized_cycle='W=[A,T+[A-B,y]-[C-D,x]]',U_faces=['W','0','0','0'],generator_weights={'R1':3,'R2':3,'R3':3,'S1':3,'S2':3,'S3':3,'T0':4,'T1':4,'T2':4,'U':7,'x':1,'y':1},degree3_generators=g[3],degree3_faces=[{z:encp(p)for z,p in m.items()}for m in d[3]],degree2_degeneracies=[{z:encp(p)for z,p in m.items()}for m in sg[2]],identities=checks,identity_count=len(checks),nonzero_W=True,W=encp(W),interval_degree3_labels=['0000','0001','0011','0111','1111'],both_endpoint_U_fillers=True,full_resolution_claimed=False,all_matching_fillers_claimed=False,automatic_promotions=0)
(D/'heisenberg-degree3-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('degree3 identities',len(checks))
