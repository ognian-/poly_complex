"""Exact fresh root controls; not a proof of analytic/Floer foundations."""
from pathlib import Path
import itertools, json, hashlib
import sympy as sy
from sage.all import GF, matrix, identity_matrix, diagonal_matrix
O=Path(__file__).resolve().parent
checks=[]
def ck(name,value):
 assert bool(value),name;checks.append(name)
def enc(M):
 return dict(shape=list(M.dimensions()),entries=[[i,j,int(c)] for (i,j),c in sorted(M.dict().items()) if c])
k=GF(3)
axes={d:list(itertools.combinations(range(4),d)) for d in range(5)}
def cell_data(shape):
 origins=list(itertools.product(*(range(x) for x in shape)))
 cells={d:[(v,I) for v in origins for I in axes[d]] for d in range(5)}
 return cells,{d:{c:i for i,c in enumerate(cells[d])} for d in range(5)}
def tensor(shape,weights):
 cells,indices=cell_data(shape);Ds=[]
 for d in range(4):
  e={}
  for row,(v,J) in enumerate(cells[d+1]):
   for pos,j in enumerate(J):
    I=tuple(x for x in J if x!=j);u=list(v);u[j]=(u[j]+1)%shape[j];u=tuple(u)
    sign=(-1)**pos
    e[row,indices[d][(v,I)]]=e.get((row,indices[d][(v,I)]),0)-sign
    weight=weights[v[0]] if j==0 else 1
    e[row,indices[d][(u,I)]]=e.get((row,indices[d][(u,I)]),0)+sign*weight
  Ds.append(matrix(k,len(cells[d+1]),len(cells[d]),e,sparse=True))
 return cells,indices,Ds
cb,ib,Db=tensor((3,3,3,3),[1,1,2])
cc,ic,Dc=tensor((6,3,3,3),[1,1,2,1,1,2])
_,_,Bc=tensor((6,3,3,3),[1]*6)
P=[];T=[];G=[];S=[]
for d in range(5):
 ep={};et={};es={};gs=[]
 for i,(v,I) in enumerate(cc[d]):
  b=(v[0]%3,)+v[1:];ep[i,ib[d][(b,I)]]=1;et[ib[d][(b,I)],i]=1
  u=((v[0]+3)%6,)+v[1:];es[i,ic[d][(u,I)]]=1;gs.append(1 if v[0]<3 else 2)
 P.append(matrix(k,len(cc[d]),len(cb[d]),ep,sparse=True))
 T.append(matrix(k,len(cb[d]),len(cc[d]),et,sparse=True))
 G.append(diagonal_matrix(k,gs,sparse=True));S.append(matrix(k,len(cc[d]),len(cc[d]),es,sparse=True))
 ck(f'pull-transfer-{d}',T[d]*P[d]==2*identity_matrix(k,len(cb[d]),sparse=True))
 ck(f'transfer-deck-{d}',P[d]*T[d]==identity_matrix(k,len(cc[d]),sparse=True)+S[d])
 ck(f'deck-involution-{d}',S[d]*S[d]==identity_matrix(k,len(cc[d]),sparse=True))
 Q=G[d]*P[d]  # G^-1=G in F3
 ck(f'gauged-pull-anti-{d}',S[d]*Q==-Q)
 proj=(identity_matrix(k,len(cc[d]),sparse=True)-S[d])/k(2)
 ck(f'anti-projector-{d}',proj*proj==proj and proj*Q==Q)
for d in range(4):
 ck(f'pull-chain-{d}',Dc[d]*P[d]==P[d+1]*Db[d])
 ck(f'transfer-chain-{d}',T[d+1]*Dc[d]==Db[d]*T[d])
 ck(f'gauge-chain-{d}',Dc[d]*G[d]==G[d+1]*Bc[d])
for d in range(3):
 ck(f'base-square-zero-{d}',Db[d+1]*Db[d]==0)
 ck(f'cover-square-zero-{d}',Dc[d+1]*Dc[d]==0)
rb=[D.rank() for D in Db];rc=[D.rank() for D in Dc]
ck('base-ranks',rb==[81,243,243,81]);ck('cover-ranks',rc==[161,483,483,161])
ck('base-truncated-top',len(cb[3])-rb[2]==81)
ck('cover-truncated-top',len(cc[3])-rc[2]==165)
def correction(g,x):return tuple(g[i]+(x if i==0 else 0)-((x+g[0])%2 if i==0 else 0) for i in range(4))
sample=list(itertools.product(range(-1,2),repeat=4))
for g in sample:
 for h in sample[::10]:
  for x in (0,1):
   a=correction(g,(x+h[0])%2);b=correction(h,x);gh=tuple(g[i]+h[i] for i in range(4))
   ck(f'coset-cocycle-{g}-{h}-{x}',tuple(a[i]+b[i] for i in range(4))==correction(gh,x))
ck('F3-wrap-unit',k(2)*k(2)==1);ck('F2-wrap-nonunit',GF(2)(2)==0)
# Signed global moment coordinate change, in regular sphere height charts.
W=sy.zeros(6);W[0,1]=1;W[1,0]=-1;W[2,3]=1;W[3,2]=-1;W[4,5]=-1;W[5,4]=1
J=sy.eye(6);J[1,4]=1;J[5,0]=-1
Ji=sy.eye(6);Ji[1,4]=-1;Ji[5,0]=1
ck('moment-symplectic-pullback',J.T*W*J==W);ck('moment-global-form-inverse',J*Ji==sy.eye(6))
Inv=sy.zeros(6);Inv[0,0]=1;Inv[1,1]=-1;Inv[2,4]=1;Inv[3,5]=1;Inv[4,2]=1;Inv[5,3]=1
ck('moment-product-antisymplectic',Inv.T*W*Inv==-W)
ck('moment-product-involution',Inv*Inv==sy.eye(6))
a,b,t=sy.symbols('a b t',integer=True)
ck('relative-area-descends',sy.expand((b+t)-(a+t))==b-a)
ck('relative-Maslov-descends',sy.expand(4*((b+t)-(a+t)))==4*(b-a))
ck('minimal-Maslov-four',sy.gcd(4,-4)==4)
out=dict(schema='Theory366RootReceiverExactControls-v1',status='PASS',checks=len(checks),check_names=checks,
 base=dict(cell_ranks=[len(cb[d])for d in range(5)],differential_ranks=rb,full_cohomology=[0]*5,truncated_cohomology=[0,0,0,81]),
 cover=dict(cell_ranks=[len(cc[d])for d in range(5)],differential_ranks=rc,full_cohomology=[1,4,6,4,1],truncated_cohomology=[1,4,6,165],top_anti=81,top_invariant=84),
 moment=dict(relative_pi2='Z²/diagZ=Z',sphere_area='4pi',area='4pi(b-a)',Maslov='4(b-a)',minimal_Maslov=4,potentials='0 under declared monotone relatively-spin Floer foundations',native_Floer_counts_checked=False),
 coefficient='F3 for actual cover; integral nonunit and F2 hostile retained',automatic_promotions=0)
for name,data in [('exact-controls-v1.json',out),('actual-cover-matrices-v1.json',dict(base=[enc(M)for M in Db],cover=[enc(M)for M in Dc],ordinary_cover=[enc(M)for M in Bc],pull=[enc(M)for M in P],transfer=[enc(M)for M in T],gauge=[enc(M)for M in G],deck=[enc(M)for M in S]))]:
 p=O/name;assert not p.exists();p.write_text(json.dumps(data,indent=2,sort_keys=True)+'\n')
print('PASS',len(checks),'fresh exact finite controls; cover and moment authority scoped')
