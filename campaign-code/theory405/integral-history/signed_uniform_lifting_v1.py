from sage.all import *
from pathlib import Path
from collections import Counter
import json,gzip
D=Path(__file__).parent;s=Path('campaign-code/theory404/integral-history/signed_firstmap_v2.py').read_text();ns={'__file__':__file__};exec(s[:s.index('A14,K14')],ns);basis,mons,pmul=ns['basis'],ns['mons'],ns['pmul'];units=mons(1)
from functools import lru_cache
basis=lru_cache(None)(basis);mons=lru_cache(None)(mons)
def left(v,degree,u):
 src,dst=mons(degree-2),mons(degree-1);out=vector(ZZ,5*len(dst))
 for rel in range(5):
  for j,m in enumerate(src):
   if v[rel*len(src)+j]:
    e,sg=pmul(u,m);out[rel*len(dst)+dst.index(e)]+=sg*v[rel*len(src)+j]
 return out
def target_left(v,degree,u):
 src,dst=mons(degree),mons(degree+1);out=vector(ZZ,len(dst))
 for j,m in enumerate(src):
  e,sg=pmul(u,m);out[dst.index(e)]+=sg*v[j]
 return out
def monomial_preimage(m):
 degree=sum(m);coeff=mons(degree-2);k=next(i for i in range(3)if m[i]>=2);a=list(m);a[k]-=2;v=vector(ZZ,5*len(coeff));_,sg=pmul(tuple(a),tuple(2*int(i==k)for i in range(3)));v[(2+k)*len(coeff)+coeff.index(tuple(a))]=sg;return v
def lift(z,d):
 assert d>=6
 co=mons(d-2);ws=[vector(ZZ,5*len(mons(d-3)))for _ in units]
 for r in range(5):
  for j,m in enumerate(co):
   a=z[r*len(co)+j]
   if a:
    q=next(i for i,u in enumerate(units)if all(m[t]>=u[t]for t in range(3)));u=units[q];small=tuple(m[t]-u[t]for t in range(3));_,sg=pmul(u,small);ws[q][r*len(mons(d-3))+mons(d-3).index(small)]+=sg*a
 Aprev,Kprev,rest=basis(d-1);ys=[Aprev*w for w in ws];assert sum((target_left(y,d-1,u)for y,u in zip(ys,units)),vector(ZZ,len(mons(d))))==0
 # For each total monomial, eliminate all noncanonical summands with signed Koszul pairs.
 for m in mons(d):
  possible=[i for i,u in enumerate(units)if all(m[t]>=u[t]for t in range(3))];pivot=possible[0];p=units[pivot]
  for q in possible[1:]:
   u=units[q];mm=tuple(m[t]-u[t]for t in range(3));a=ys[q][mons(d-1).index(mm)]
   if not a:continue
   base=tuple(m[t]-u[t]-p[t]for t in range(3));f=monomial_preimage(base);_,sg=pmul(p,base);coef=a*sg
   # u*p=-p*u, hence u*(p f)+p*(u f)=0.
   wu=coef*left(f,d-2,p);wp=coef*left(f,d-2,u)
   ws[q]-=wu;ws[pivot]-=wp;ys[q]-=Aprev*wu;ys[pivot]-=Aprev*wp
 assert all(y==0 for y in ys)
 assert sum((left(w,d-1,u)for w,u in zip(ws,units)),vector(ZZ,len(z)))==z
 return vector(ZZ,[w[i]for w in ws for i in rest])
d=16;A,K,rest=basis(d);Ap,Kp,rp=basis(d-1);U=block_matrix([[matrix(ZZ,[left(v,d-1,u)for v in Kp.columns()]).T for u in units]])
cols=[]
for j,v in enumerate(K.columns()):
 cols.append(lift(v,d))
C=matrix(ZZ,cols).T;assert U*C==K and A*U==0
enc=lambda M:{'shape':list(M.dimensions()),'entries':[[int(i),int(j),int(v)]for(i,j),v in sorted(M.dict().items())]}
out={'schema':'Theory405UniformIntegralSignedSyzygyLifting-v1','receiver':'Original signed LEFT skew polynomial module of5quadratic relations overZ','degree16':{'coefficient_shape':list(A.dimensions()),'kernel_rank':K.ncols(),'first_map_shape':list(U.dimensions()),'right_inverse_in_kernel_coordinates':enc(C),'first_map':enc(U),'primitive_kernel':enc(K),'all_integer_lifting_identity':True},'uniform_theorem':'For every d>=6, K_d=x K_(d-1)+y K_(d-1)+z K_(d-1) integrally, where K_d is the coefficient kernel of the literal5relations.','proof':'A_(d-2) is integrally onto for d>=6 by unit-square pivots. Lift a kernel vector to three first-variable components. Their images form a Koszul relation on the skew polynomial ring. Decompose monomialwise into signed pair relations u⊗p f+p⊗u f using the unit-square preimage f of each degree(d-2) monomial; these adjustments leave the original lift unchanged and make all components lie in K_(d-1). No division by6,2,4,8 or nonunit occurs.','changed_valid_input':'Every447primitive degree16kernel generator has an explicit integral lift through the1167-column firstmap.','hostile':'Unsigned commutation in the pair correction makes u p+p u become2up instead of0 and violates the construction overZ. The boundd>=6 requires A_(d-2)surjective; degree4torsion remains untouched.','remaining':'This proves eventual first-syzygy generation, not an untruncated minimal higher resolution, geometric target cell adapter or cup map.','automatic_promotions':0}
(D/'signed-uniform-lifting-v1.json.gz').write_bytes(gzip.compress((json.dumps(out,sort_keys=True)+'\n').encode(),mtime=0));print('PASS uniform integral signed first-syzygy generation d>=6, degree16 rank',K.ncols())
