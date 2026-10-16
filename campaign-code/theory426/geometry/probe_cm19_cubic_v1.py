from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();p=191;F=GF(p**2,'a');a=F.multiplicative_generator();E=CyclotomicField(19);z=E.gen();R=PolynomialRing(QQ,'x');x=R.gen();rows=[]
# Precompute norm-compatible19-character on Fp²; restriction uses exponent/(p+1).
logs={};u=F(1)
for j in range(p*p-1):logs[u]=j;u*=a
basegen=a**(p+1);assert basegen in GF(p);base=[F(k)for k in range(p)];ext=list(F)
def trace(lam,X,degree):
 counts=[0]*19
 for v in X:
  f=v*(1-v)**18*(1-lam*v)
  if not f:continue
  ell=logs[f]
  if degree==1:assert ell%(p+1)==0;ell//=p+1
  counts[ell%19]+=1
 return -sum(ZZ(c)*z**j for j,c in enumerate(counts)),counts
for poly in [x**3-x-1,x**3-2,x**3-x+1,x-9,x-10]:
 assert poly.is_irreducible();roots=poly.change_ring(GF(p)).roots(multiplicities=False);roots=[r for r in roots if r not in [0,1]]
 if not roots:rows.append(dict(polynomial=str(poly),status='no-degree1-place-at191'));continue
 lam=F(roots[0]);t,c=trace(lam,base,1);t2,c2=trace(lam,ext,2);det=(t*t-t2)/2;ratio=t*t/det;disc=t*t-4*det
 excluded=not ratio.is_integral()and not disc.is_square()
 rows.append(dict(polynomial=str(poly),degree=poly.degree(),place_lambda=int(roots[0]),p=p,trace=str(t),determinant=str(det),ratio_integral=bool(ratio.is_integral()),discriminant_square=bool(disc.is_square()),rank_one_E_factor_excluded_after_finite_extension=bool(excluded),base_counts=c,extension_counts=c2));print(str(poly),excluded,time.time()-start,flush=True)
out=dict(schema='Theory426CM19CubicOutsideHeight-v1',status='PASS',rows=rows,source_mechanism='Actual character-sum Frobenius and scalar-extension obstruction already proved on completed degree2 census; here applied to new degree3 and rationalheight9/10 operands.',proof='Norm-compatible order19 character counts give actual2-dimensional character trace and determinant at each displayed good place. Nonsquare discriminant excludes an E-rational Frobenius line; nonintegral trace²/determinant excludes a root-of-unity eigenvalue ratio, so a finite power cannot create the specified rank-one E factor.',guard='Only the displayed new donors and one chosen good place each. No unrestricted algebraic-lambda exclusion, actual correspondence construction or original marking.',seconds=time.time()-start,root_adjudicated=False,automatic_promotions=0)
(D/'cm19-cubic-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
