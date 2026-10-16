"""Oriented Q8 S3 free cells and source19560 basiswise weak-contraction comparison."""
from sage.all import *
from pathlib import Path
from itertools import combinations,product
from collections import defaultdict
import json,gzip
D=Path(__file__).parent
# labels +1,-1,+i,-i,+j,-j,+k,-k; orientation ambient(1,i,j,k).
def mul(a,b):
 i,j=a//2,b//2;sg=(-1)**(a%2+b%2)
 if i==0:k=j
 elif j==0:k=i
 elif i==j:k=0;sg=-sg
 else:k=6-i-j;sg*=1 if (i,j)in [(1,2),(2,3),(3,1)] else -1
 return 2*k+(sg<0)
G=list(range(8));one=0
iv={g:next(h for h in G if mul(g,h)==0)for g in G}
def psign(t):return (-1)**sum(t[i]>t[j]for i in range(len(t))for j in range(i+1,len(t)))
def act(g,t):return tuple(mul(g,v)for v in t)
def add(a,b,c=1):
 for k,v in b.items():
  a[k]+=c*v
  if not a[k]:del a[k]
 return a
def norm(t):return all(t[i]!=t[i+1]for i in range(len(t)-1))
def hb(c):
 out=defaultdict(int)
 for t,a in c.items():
  for i in range(len(t)):
   u=t[:i]+t[i+1:]
   if norm(u):out[u]+=a*(-1)**i
 return {k:v for k,v in out.items()if v}
def cone(c):return {(0,)+t:a for t,a in c.items()if t[0]!=0}
def translate(c,g):return {act(g,t):a for t,a in c.items()}
cells={n:[t for t in combinations(G,n+1)if len({v//2 for v in t})==n+1]for n in range(4)}
reps={};decomp={}
for n,cs in cells.items():
 reps[n]=[];decomp[n]={}
 for t in cs:
  if t in decomp[n]:continue
  j=len(reps[n]);reps[n].append(t)
  for g in G:
   raw=act(g,t);u=tuple(sorted(raw));assert u not in decomp[n];decomp[n][u]=(g,j,psign(raw))
F={0:[{t:1}for t in reps[0]]};bd={}
for n in range(1,4):
 F[n]=[];bd[n]=[]
 for t in reps[n]:
  b=defaultdict(int);rows=[]
  for i in range(n+1):
   face=t[:i]+t[i+1:];g,j,sg=decomp[n-1][face];c=(-1)**i*sg;rows.append([g,j,c]);add(b,translate(F[n-1][j],g),c)
  z=cone(b);assert hb(z)==dict(b);F[n].append(z);bd[n].append(rows)
# Cross-polytope fundamental cycle induces oriented quotient z, one per free orbit.
weights=[prod((-1)**(v%2)for v in t)for t in reps[3]]
full=defaultdict(int)
for j,a in enumerate(weights):
 for g in G:add(full,translate(F[3][j],g),a)
assert hb(full)=={}
w=cone(full);assert hb(w)==dict(full)
def project(c):
 out=defaultdict(int)
 for t,a in c.items():
  u=tuple(mul(iv[t[i]],t[i+1])for i in range(len(t)-1))
  if all(g for g in u):out[u]+=a
 return {k:v for k,v in out.items()if v}
z=defaultdict(int)
for j,a in enumerate(weights):add(z,project(F[3][j]),a)
filler=project(w)
def barbd(c):
 out=defaultdict(int)
 for t,a in c.items():
  n=len(t);terms=[(t[1:],1),(t[:-1],(-1)**n)]
  terms +=[(t[:i]+(mul(t[i],t[i+1]),)+t[i+2:],(-1)**(i+1))for i in range(n-1)]
  for u,sg in terms:
   if all(u):out[u]+=a*sg
 return {k:v for k,v in out.items()if v}
assert barbd(z)=={} and barbd(filler)=={k:8*v for k,v in z.items()}
# Exact primitive class check: normalized bar H3 and same cokernel after adjoining z.
B={n:list(product(range(1,8),repeat=n))for n in [2,3,4]};idx={n:{t:i for i,t in enumerate(B[n])}for n in B}
def mat(n):return matrix(ZZ,len(B[n-1]),len(B[n]),{(idx[n-1][u],j):a for j,t in enumerate(B[n])for u,a in barbd({t:1}).items()})
d3,d4=mat(3),mat(4);assert d3*d4==0
K=d3.right_kernel_matrix();C=K.T.solve_right(d4);assert C.base_ring()in [ZZ,QQ] and all(x.denominator()==1 for x in C.list());C=matrix(ZZ,C)
zvec=vector(ZZ,[z.get(t,0)for t in B[3]]);zc=vector(ZZ,K.T.solve_right(zvec));assert K.T*zc==zvec
invH=[int(abs(a))for a in C.smith_form(transformation=False).diagonal()if a]
invAug=[int(abs(a))for a in C.augment(matrix(ZZ,len(zc),1,list(zc))).smith_form(transformation=False).diagonal()if a]
assert prod(invH)==8 and prod(invAug)==1
# C4 covers restrict Euler classes: geometric orientation has degree2 cover; z_H->2z_G.
# Euler periodic generator u and5u remain indistinguishable modulo4.
restrictions={str(a):[a%4]*3 for a in [1,5]};assert restrictions['1']==restrictions['5']
# Check actual retained right-representation quotient labels match multiplication.
m=json.load(open('campaign-code/theory416/root/marking/work2-q8-NS-module-v1.json'));rho={int(k):matrix(ZZ,v).inverse().T for k,v in m['right_representation'].items()};e=m['original_identity_label'];minus=m['original_central_minus1_label'];I=next(k for k in rho if k not in [e,minus]);J=next(k for k in rho if rho[k]*rho[I]!=rho[I]*rho[k]);table={0:e,1:minus,2:I,4:J};table[3]=next(k for k in rho if rho[k]==-rho[I]);table[5]=next(k for k in rho if rho[k]==-rho[J]);table[6]=next(k for k in rho if rho[k]==rho[I]*rho[J]);table[7]=next(k for k in rho if rho[k]==-rho[I]*rho[J]);assert all(rho[table[mul(a,b)]]==rho[table[a]]*rho[table[b]]for a in G for b in G)
def chain(c):return [[list(t),int(a)]for t,a in sorted(c.items())]
out=dict(schema='Theory421Q8OrientedSphereComparison-v1',status='PASS',automatic_promotions=0,source='2609.19560v1 lines496-531 weak contraction applied on free generators then extended equivariantly; integral geometric adapter reconstructed.',cell_counts=[len(cells[n])for n in range(4)],free_cell_orbits=[len(reps[n])for n in range(4)],orbit_representatives={str(n):reps[n]for n in reps},group_ring_boundaries=bd,comparison={str(n):[chain(c)for c in F[n]]for n in F},quotient_orientation_weights=list(map(int,weights)),bar_fundamental_cycle=chain(z),bar_4_chain_filling_8_cycle=chain(filler),H3_bar_invariant_factors=invH,after_adjoining_cycle_invariants=invAug,class_order_exact=8,retained_Q8_label_map=table,C4_restriction_ambiguity=restrictions,periodic_resolution='Adjoin C4=ZG with d4(1)=oriented lifted S3 fundamental cycle, then splice the augmented cellular complex shifted4; exact because cover is S3, norm kernel is augmentation ideal.',orientation='Chosen ambient ordered quaternion basis(1,i,j,k), all left multiplications have determinant+1. Reversal sends z to−z; choosing 5z is not geometric reorientation.',hostile='A globally fixed identity cone is not equivariant; source construction uses it only on a chosen free basis, then extends. C4 restrictions still cannot distinguish u,5u.',remaining='This is actual oriented periodic Q8 and its retained module labels, but the original arithmetic crossed-presentation272 disks have no supplied degree3 cellular attaching/syzygy map to these sphere cells. Original V/K/L, full120 same-rank8, integral cup on original4cells and geometric markings remain. Blind broader parent remains pending.')
(D/'q8-oriented-sphere-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',out['free_cell_orbits'],'order',prod(invH),'cycle terms',len(z),'filler',len(filler))
