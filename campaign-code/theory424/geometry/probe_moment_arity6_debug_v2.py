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

l5={}
for row in json.load(open('campaign-code/theory423/geometry/moment-arity5-output-v1.json'))['arity5_nonzero_values']:
 l5[tuple(zip(row['degrees'],row['basis_indices']))]=vector(K,list(map(K,row['value'])))
n=6;alln=list(product(basis,repeat=n));keys=sorted({canonical(xx)[0]for xx in alln}-{None});ops={2:l2,3:l3,4:l4,5:l5};obs={}
for xx in keys:
 vv=sum((inner_outer(xx,i,ops[i],ops[n+1-i])for i in range(2,n)),Z)
 if vv:obs[xx]=vv
print('K6canonical',len(keys),len(obs),time.time()-start,flush=True)
def expand(table):
 out={}
 for xx in alln:
  key,sg=canonical(xx)
  if key in table:out[xx]=sg*table[key]
 return out
obs=expand(obs)
assert all(dt(obs,xx,3-n)==0 for xx in keys)
def hom(v,deg):return vector(K,[-(v[1]+g*v[0])/(2*g),0,v[0]/g])if deg==1 else Z
def proj(v,deg):return vector(K,[0,v[1],0])if deg==0 else vector(K,[0,0,v[2]])if deg==1 else Z
def eval_mult(table,vs,degs):
 if any(a not in [0,1]for a in degs):return Z
 out=Z
 nz=[[(i,c)for i,c in enumerate(v)if c]for v in vs]
 for vals in product(*nz):
  ids=[v[0]for v in vals];c=prod(v[1]for v in vals);out+=c*table.get(tuple(zip(degs,ids)),Z)
 return out
@lru_cache(None)
def raw(xx):
 degs=[a[0]for a in xx];vv=[B[a[1]]for a in xx];ans=hom(obs.get(xx,Z),sum(degs)+3-n)
 for i in range(n):
  if degs[i]==1:
   aa=[proj(vv[j],degs[j])if j<i else hom(vv[j],degs[j])if j==i else vv[j]for j in range(n)];dd=list(degs);dd[i]-=1
   ans+=(-1)**(3-n+sum(degs[:i]))*proj(eval_mult(obs,aa,dd),sum(dd)+3-n)
 return -ans
ln={}
for xx in keys:
 # All repeated basis elements are odd. Their permutations have graded sign +1.
 pp=set(permutations(xx));vv=sum((canonical(yy)[1]*raw(yy)for yy in pp),Z)/len(pp)
 if vv:ln[xx]=vv
ln=expand(ln)
fail=[xx for xx in keys if dt(ln,xx,2-n)+obs.get(xx,Z)!=0]
print('l6',len(ln),'fail',len(fail),time.time()-start,flush=True)

if fail:
 xx=fail[0];print('FAILDETAIL',xx,dt(ln,xx,2-n),obs.get(xx,Z),flush=True)
 print('rawdelta',dt({yy:raw(yy)for yy in [xx]+[tuple(list(xx[:i])+[(1,zz)]+list(xx[i+1:]))for i in range(n)if xx[i][0]==0 for zz in range(3)]},xx,2-n),flush=True)
assert not fail,fail[:1]
rows=[dict(degrees=[a[0]for a in xx],basis_indices=[a[1]for a in xx],value=list(map(str,v)))for xx,v in sorted(ln.items())]
canonrows=[r for r in rows if tuple(zip(r['degrees'],r['basis_indices']))in keys]
dens=sorted(set(str(c.denominator())for v in ln.values()for c in v));intg1=sorted(set(str(c(g=1).denominator())for v in ln.values()for c in v));hostile=len(obs)
out=dict(schema='Theory424MomentArity6-v1',status='PASS',receiver='Original tracefree cellular sl2, unchanged l1 through l5',arity6_identity_tests=len(alln),canonical_input_count=len(keys),nonzero_obstruction_count=len(obs),arity6_nonzero_count=len(ln),arity6_canonical_values=canonrows,coefficient_denominators=dens,g1_denominators=intg1,hostile_zero_l6_failures=hostile,construction='l6=-Alt(hK6-ipK6h_tensor); odd Hom degree sign essential',remaining='Arity7+, integral or divided compatible lower operations, actual ambient Floer/brane/quilt/Novikov and six physical insertions',automatic_promotions=0,seconds=time.time()-start)
(D/'moment-arity6-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',time.time()-start)
