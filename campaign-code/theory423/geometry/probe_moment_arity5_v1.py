from sage.all import *
from pathlib import Path
from itertools import product,combinations,permutations
import json,time
D=Path(__file__).parent;start=time.time();R=PolynomialRing(QQ,'g');g=R.gen();K=R.fraction_field();Z=vector(K,[0,0,0]);B=[vector(K,[int(i==j)for j in range(3)])for i in range(3)]
H=matrix(K,[[1,0],[0,-1]]);E=matrix(K,[[0,1],[0,0]]);F=matrix(K,[[0,0],[1,0]]);bs=[H,E,F];T=matrix(K,[[1,g],[0,1]]);P=matrix(K,[[1,0],[0,0]])
mat=lambda a:sum((a[i]*bs[i]for i in range(3)),zero_matrix(K,2));vec=lambda a:vector(K,[a[0,0],a[0,1],a[1,0]])
ad=lambda a:T*a*T.inverse();pr=lambda a:a-a.trace()*P
basis=tuple(product(range(2),range(3)));dtab={a:vec(ad(bs[a[1]])-bs[a[1]])if a[0]==0 else Z for a in basis}
l2={}
for (da,ia),(db,ib)in product(basis,repeat=2):
 a,b=bs[ia],bs[ib];v=a*b-b*a if da==db==0 else pr(a*b-b*ad(a))if(da,db)==(0,1)else-pr(b*a-a*ad(b))if(da,db)==(1,0)else zero_matrix(K,2);l2[((da,ia),(db,ib))]=vec(v)
l3={}
old=json.load(open('campaign-code/theory421/geometry/moment-full-homotopy-output-v1.json'))
for row in old['skew_values']:
 key=tuple(zip(row['degrees'],row['basis_indices']));v=list(map(K,row['value']));l3[key]=vector(K,[v[0],v[1],v[2]])
def op(table,items,coeffslot=None):
 if coeffslot is None:return table.get(tuple(items),Z)
 n,deg,v=coeffslot
 if deg not in [0,1]:return Z
 out=Z
 for j,c in enumerate(v):
  if c:
   xx=list(items);xx[n]=(deg,j);out+=c*table.get(tuple(xx),Z)
 return out

def sign(p,xx):
 s=1
 for i in range(len(p)):
  for j in range(i+1,len(p)):
   if p[i]>p[j]:s*=(-1)**(1+xx[p[i]][0]*xx[p[j]][0])
 return s

def shuffles(n,i):
 for c in combinations(range(n),i):yield c+tuple(j for j in range(n)if j not in c)

def inner_outer(xx,i,inner,outer):
 n=len(xx);j=n+1-i;out=Z
 for p in shuffles(n,i):
  aa=[xx[t]for t in p[:i]];vv=inner.get(tuple(aa),Z);deg=sum(a[0]for a in aa)+2-i
  rest=[(deg,0)]+[xx[t]for t in p[i:]]
  out+=(-1)**(i*(j-1))*sign(p,xx)*op(outer,rest,(0,deg,vv))
 return out

def dt(table,xx,opdeg):
 v=table.get(tuple(xx),Z);out=vec(ad(mat(v))-mat(v))if sum(a[0]for a in xx)+opdeg==0 else Z
 for i,a in enumerate(xx):
  if a[0]==0:out-=(1 if (opdeg+sum(x[0]for x in xx[:i]))%2==0 else -1)*op(table,list(xx),(i,1,dtab[a]))
 return out

from functools import lru_cache
l4={}
for row in json.load(open('campaign-code/theory422/geometry/moment-arity4-output-v2.json'))['arity4_nonzero_values']:
 l4[tuple(zip(row['degrees'],row['basis_indices']))]=vector(K,list(map(K,row['value'])))
def canonical(xx):
 if any(xx.count((0,j))>1 for j in range(3)):return None,0
 pp=tuple(sorted(range(len(xx)),key=lambda i:xx[i]));return tuple(xx[i]for i in pp),sign(pp,xx)
all5=list(product(basis,repeat=5));keys=sorted({canonical(xx)[0]for xx in all5}-{None})
obs={}
for xx in keys:
 v=inner_outer(xx,2,l2,l4)+inner_outer(xx,3,l3,l3)+inner_outer(xx,4,l4,l2)
 if v:obs[xx]=v
print('K5canonical',len(keys),len(obs),time.time()-start,flush=True)
def expand(table):
 out={}
 for xx in all5:
  key,sg=canonical(xx)
  if key in table:out[xx]=sg*table[key]
 return out
obs=expand(obs)
assert all(dt(obs,xx,-2)==0 for xx in keys)
def hom(v,deg):return vector(K,[-(v[1]+g*v[0])/(2*g),0,v[0]/g])if deg==1 else Z
def proj(v,deg):return vector(K,[0,v[1],0])if deg==0 else vector(K,[0,0,v[2]])if deg==1 else Z
def eval_mult(table,vs,degs):
 if any(a not in [0,1]for a in degs):return Z
 out=Z
 for ids in product(range(3),repeat=len(vs)):
  c=prod(vs[j][ids[j]]for j in range(len(vs)))
  if c:out+=c*table.get(tuple(zip(degs,ids)),Z)
 return out
@lru_cache(None)
def raw(xx):
 degs=[a[0]for a in xx];vv=[B[a[1]]for a in xx];ans=hom(obs.get(xx,Z),sum(degs)-2)
 for i in range(5):
  if degs[i]==1:
   aa=[proj(vv[j],degs[j])if j<i else hom(vv[j],degs[j])if j==i else vv[j]for j in range(5)];dd=list(degs);dd[i]-=1
   ans+=(1 if sum(degs[:i])%2==0 else -1)*proj(eval_mult(obs,aa,dd),sum(dd)-2)
 return -ans
l5={}
for xx in keys:
 vv=sum((sign(p,xx)*raw(tuple(xx[i]for i in p))for p in permutations(range(5))),Z)/120
 if vv:l5[xx]=vv
l5=expand(l5)
fail=[xx for xx in all5 if dt(l5,xx,-3)+obs.get(xx,Z)!=0]
print('l5',len(l5),'fail',len(fail),time.time()-start,flush=True)
if fail:
 print('FIRST',fail[0],dt(l5,fail[0],-3),obs.get(fail[0],Z));raise AssertionError('K5 notexact')
rows=[dict(degrees=[a[0]for a in xx],basis_indices=[a[1]for a in xx],value=list(map(str,v)))for xx,v in sorted(l5.items())]
out=dict(schema='Theory423MomentArity5-v1',status='PASS',receiver='Original tracefree cellular sl2 complex with the unchanged acceptedl1,l2,l3,l4 overQ(g)',source_mechanisms=['2609.23527v1 shuffleidentity','2609.34822 naturalHomcontraction directlychecked; no degree>=2DGCAtransfertheorem cast'],arity5_identity_tests=len(all5),canonical_input_count=len(keys),nonzero_obstruction_count=len(obs),arity5_nonzero_count=len(l5),arity5_nonzero_values=rows,coefficient_denominators=sorted(set(str(c.denominator())for v in l5.values()for c in v)),construction='K5=sumSh(2,3)l4(l2)+sumSh(3,2)l3(l3)+sumSh(4,1)l2(l4); l5=-Alt(hK5+ipK5h_tensor), with actualsourceKoszulsigns',g0_guard='Original422 l4 hasdenominatorsg andsuppliedl2,l3 alreadyobstructarity4 atg0; no extensionthereasserted',hostiles=['zero l5 changesactualK5 ifnonzero','degree0/1receiverpreventsborrowingfiniteexponentialDGCAtheorem','Q(g)notintegral'],remaining='Arity6+coherence, genuineambientFloer/brane/quilt/Novikov andsixphysicalinsertions; alternate loweroperationsatg0',automatic_promotions=0,seconds=time.time()-start)
(D/'moment-arity5-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS')
