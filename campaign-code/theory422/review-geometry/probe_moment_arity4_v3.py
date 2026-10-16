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
  if a[0]==0:out-=(-1 if (opdeg+sum(x[0]for x in xx[:i])) % 2 else 1)*op(table,list(xx),(i,1,dtab[a]))
 return out
# Determine sign from full actual n3 equations, not a convention guess.
triples=list(product(basis,repeat=3));ok=[s for s in [1,-1]if all(inner_outer(xx,2,l2,l2)+s*dt(l3,xx,-1)==0 for xx in triples)];assert len(ok)==1,ok
l3={k:ok[0]*v for k,v in l3.items()};quad=list(product(basis,repeat=4));obs={xx:inner_outer(xx,2,l2,l3)+inner_outer(xx,3,l3,l2)for xx in quad};obs={k:v for k,v in obs.items()if v}
print('l3sign',ok[0],'nonzeroarity4',len(obs),time.time()-start,flush=True)
assert all(dt(obs,xx,-1)==0 for xx in quad),'arity4 obstruction is not closed'
def hom(v,deg):return vector(K,[-(v[1]+g*v[0])/(2*g),0,v[0]/g])if deg==1 else Z
def proj(v,deg):return vector(K,[0,v[1],0])if deg==0 else vector(K,[0,0,v[2]])if deg==1 else Z
# h_out K - ip K h_tensor; iterate the tensor homotopy explicitly.
def eval_mult(table,vs,degs):
 if any(a not in [0,1]for a in degs):return Z
 out=Z
 for ids in product(range(3),repeat=len(vs)):
  c=prod(vs[j][ids[j]]for j in range(len(vs)))
  if c:out+=c*table.get(tuple(zip(degs,ids)),Z)
 return out
raw={}
for xx in quad:
 degs=[a[0]for a in xx];vv=[B[a[1]]for a in xx];ans=hom(obs.get(xx,Z),sum(degs)-1)
 for i in range(4):
  if degs[i]==1:
   aa=[proj(vv[j],degs[j])if j<i else hom(vv[j],degs[j])if j==i else vv[j]for j in range(4)];dd=list(degs);dd[i]-=1
   ans-=(-1)**sum(degs[:i])*proj(eval_mult(obs,aa,dd),sum(dd)-1)
 if ans:raw[xx]=-ans
l4={}
for xx in quad:
 vv=sum((sign(p,xx)*raw.get(tuple(xx[i]for i in p),Z)for p in permutations(range(4))),Z)/24
 if vv:l4[xx]=vv
fail=[xx for xx in quad if dt(l4,xx,-2)+obs.get(xx,Z)!=0];assert not fail,fail[:1]
# Record the coefficient denominators and actual obstruction at g=0.
dens=sorted(set(str(c.denominator())for v in l4.values()for c in v));poly=all(c.denominator().degree()==0 for v in l4.values()for c in v)
obs0=[dict(degrees=[a[0]for a in xx],basis_indices=[a[1]for a in xx],value=[str(c(g=0))for c in v])for xx,v in obs.items()if any(c(g=0)!=0 for c in v)]
rows=[dict(degrees=[a[0]for a in xx],basis_indices=[a[1]for a in xx],value=list(map(str,v)))for xx,v in sorted(l4.items())]
out=dict(schema='Theory422MomentArity4-v2',status='PASS',source='2609.23527v1 definitionLinfty andcontraction equations lines675-785',receiver='Original6-dimensional tracefree cellular complex, original projectedl2 and suppliedl3',old_l3_sign_for_source_convention=ok[0],arity4_obstruction_nonzero=len(obs),arity4_nonzero_values=rows,arity4_nonzero_count=len(rows),arity4_identity_tests=len(quad),arity3_reconstruction_tests=len(triples),coefficient_denominators=dens,extends_to_g0=poly,g0_nonzero_obstruction_count=len(obs0),g0_first_witness=obs0[0]if obs0 else None,construction='K4=sumSh(2,2)l3(l2)-sumSh(3,1)l2(l3); l4=-Alt(hK4-ipK4h_tensor); fullHom differential d*l4-l4*d_tensor=-K4',changed_parameters=[2,7],hostile_parameter=0,hostile='A zero l4 is valid only ifK4vanishes; denominators retained. Formalarity4 data do not identify Floer operations or originalphysical insertions.',remaining='Arity5+highercoherence, integral/divided model, actualambientFloer/brane/quilt/Novikov andsixinsertions.',automatic_promotions=0,seconds=time.time()-start)
(D/'moment-arity4-output-v2.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(rows),dens,time.time()-start)
