from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();P=PolynomialRing(QQ,'c');c=P.gen();K=NumberField(c**3-3,'c');c=K.gen();P=PolynomialRing(K,'a');a=P.gen();K=K.extension(a*a-3,'a');a=K.gen();c=K(c)
b=a+1 # (sqrt3+1)^2=4+2sqrt3; no redundant field extension
S=PowerSeriesRing(K,'z',default_prec=18);z=S.gen();N=16
# Same actual coordinate q=T−2=z². The two u branches are exchanged by z→−z.
r=1+z*z/2+z*(1+z*z/4).sqrt();u=c*r
assert (u/c+c/u-2-z*z).valuation()>=N
rows=[]
for vs in [1,-1]:
 v0=vs*4*a;v=v0*(((u**3+1)*(u**3+9))/v0**2).sqrt();x=(u**3+5+v)/2
 t0=b if vs==1 else 2/b
 for ts in [1,-1]:
  t=ts*t0*(x/t0**2).sqrt();w=u*t
  assert (w**3-t*(t*t-1)*(t*t-4)).valuation()>=N
  ev=lambda f:S({i:f[i]for i in range(N)if i%2==0}).add_bigoh(N)
  od=lambda f:S({i-1:f[i]for i in range(1,N)if i%2}).add_bigoh(N-1)
  te,to=ev(t),od(t);we,wo=ev(w),od(w);assert to[0]!=0 and te[0]!=0
  norm=te*te-z*z*to*to;aa=-to/norm;bb=te/norm
  assert (1/t-(aa*z+bb)).valuation()>=N-2
  assert (t-(te+z*to)).valuation()>=N-1 and (w-(we+z*wo)).valuation()>=N-1
  # Actual Möbius overlap z' =1/t=a z+b, then invert back using retained units.
  assert (aa*(-norm/to)-1).valuation()>=N-2
  # Basis matrix C and connection Q=(dC)C^-1, retaining nonconstant derivative.
  C=matrix(S,[[1,bb],[0,aa]]);Ci=matrix(S,[[1,-bb/aa],[0,1/aa]])
  Q=C.apply_map(lambda f:f.derivative())*Ci
  assert all((C*Ci-identity_matrix(S,2))[i,j].valuation()>=N-3 for i in range(2)for j in range(2))
  rows.append(dict(v_sign=vs,t_sign=ts,precision_z=N-3,base_q='z²=T−2',t_even=str(te),t_odd=str(to),w_even=str(we),w_odd=str(wo),reciprocal_a=str(aa),reciprocal_b=str(bb),norm_t=str(norm),connection_dC_Cinv=[list(map(str,row))for row in Q],nonconstant_connection=not Q.is_zero(),t0=str(ts*t0),v0=str(v0)))
out=dict(schema='Theory419SameWActualOverlap-v1',status='PASS',automatic_promotions=0,actual_receiver='Four finite ramification points of D→Eplus on same nonzero W; actual D:w³=t(t²−1)(t²−4), u=w/t and T=u/c+c/u.',field=str(K),rows=rows,source='2102.05016v3 local connection/Atiyah comparison; actual normalization equations inherited416.',authority='Finite formal actual overlap coefficients to order13, feeding inherited exact universal chain maps. Not all global Cech restrictions.',hostiles=['Discarding b loses the nonzero reciprocal constant and fails at z0.','At t0=0 the norm is not a unit; these four charts do not cover t0/infinity exceptional locus.','Finite series and actual four branch charts do not compute global d2 or reduced semiregularity.'],remaining=['Global algebraic overlap maps and six old nonfree stalks, t0/infinity, slope collisions and eight double points.','Assemble full Cech Hom and d2 using these actual local coefficients and all remaining chart restrictions.'],seconds=time.time()-start)
(D/'same-W-actual-overlap-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS four actual reciprocal overlaps',time.time()-start)
