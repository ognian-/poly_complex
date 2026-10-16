from sage.all import *
from pathlib import Path
from itertools import product,permutations
import json
D=Path(__file__).parent
src=Path('campaign-code/theory421/geometry/probe_moment_l3_v1.py').read_text();exec(src.split('rows=[];cohom_bad=[]')[0]);D=Path(__file__).parent
# Canonical contraction of C onto H0=<E>,H1=<F> overQ(g).
def hom(a,deg):
 return (-(a[0,1]+g*a[0,0])/(2*g))*H+(a[0,0]/g)*F if deg==1 else zero
def proj(a,deg):return a[0,1]*E if deg==0 else a[1,0]*F
for deg in [0,1]:
 for a in bs:
  lhs=delta(hom(a,deg))if deg==1 else hom(delta(a),1)
  assert lhs==a-proj(a,deg)
def j(abc,degs):return jac(*abc,*degs)
def hh(abc,degs):
 out=hom(j(abc,degs),sum(degs));prefix=1
 for i in range(3):
  if degs[i]==1:
   aa=[proj(abc[k],degs[k])if k<i else hom(abc[k],degs[k])if k==i else abc[k]for k in range(3)];dd=list(degs);dd[i]-=1
   if sum(dd)<=1:out+=(-1)**sum(degs[:i])*proj(j(aa,dd),sum(dd))
 return out
# J vanishes on the cohomology tensor; verify fullhomotopy on all216 tensors.
rows=[];tests=0;denoms=set()
for degs in product([0,1],repeat=3):
 for ids in product(range(3),repeat=3):
  abc=[bs[i]for i in ids];v=hh(abc,degs);lhs=delta(v)if sum(degs)==1 else zero
  for i in range(3):
   if degs[i]==0:
    aa=list(abc);aa[i]=delta(aa[i]);dd=list(degs);dd[i]=1;lhs+=(-1)**sum(degs[:i])*hh(aa,dd)
  assert lhs==j(abc,degs),(degs,ids,lhs,j(abc,degs));tests+=1
  if v:
   rows.append(dict(degrees=list(degs),basis_indices=list(ids),value=list(map(str,v.list()))));denoms.update(str(c.denominator())for c in v.list())
# Antisymmetrize with Koszul signs overQ. This keeps chainhomotopy becauseJ
# is graded alternating. This is exact arity3 data, not higher coherence.
def alt(abc,degs):
 out=zero
 for perm in permutations(range(3)):
  sign=1
  for i in range(3):
   for k in range(i+1,3):
    if perm[i]>perm[k]:sign*=(-1)**(1+degs[perm[i]]*degs[perm[k]])
  out+=sign*hh([abc[i]for i in perm],[degs[i]for i in perm])
 return out/6
arows=[];aden=set()
for degs in product([0,1],repeat=3):
 for ids in product(range(3),repeat=3):
  abc=[bs[i]for i in ids];v=alt(abc,degs);lhs=delta(v)if sum(degs)==1 else zero
  for i in range(3):
   if degs[i]==0:
    aa=list(abc);aa[i]=delta(aa[i]);dd=list(degs);dd[i]=1;lhs+=(-1)**sum(degs[:i])*alt(aa,dd)
  assert lhs==j(abc,degs),(degs,ids,'alt')
  if v:arows.append(dict(degrees=list(degs),basis_indices=list(ids),value=list(map(str,v.list()))));aden.update(str(c.denominator())for c in v.list())
out=dict(schema='Theory421MomentFullJacobiHomotopy-v1',status='PASS',field='Q(g),g!=0',basis=['H','E12','E21'],d=['dH=-2gE','dE=0','dF=gH-g²E'],contraction=dict(p0='bE',p1='cF',h1='-(b+ga)/(2g)H+(a/g)F'),raw_values=rows,raw_denominators=sorted(denoms),skew_values=arows,skew_denominators=sorted(aden),identity='J=dH3+H3d_tensor, full216basisinputs; Alt(H3) satisfies sameidentity',construction='H3=hJ+ip J h_tensor; h_tensor=h⊗1⊗1+ip⊗h⊗1+ip⊗ip⊗h withKoszulsigns',hostile='Target-only hJ fails on6triples withFcomponent±2g; sourcehomotopyterms repair them. Rationalantisymmetrization isnotintegraltransfer.',remaining='Arity4+coherence andintegral/dividedrefinement; actualFloer/brane/quilt/Novikovsixinsertions.',automatic_promotions=0)
(D/'moment-full-homotopy-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS216 raw andalternating',denoms,aden)
