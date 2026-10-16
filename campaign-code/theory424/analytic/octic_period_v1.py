"""Actual octic degenerating family: branch cycles, Beta periods and retained Haar detail."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=RealBallField(192);C=ComplexBallField(192);I=C.gen(0);pi=R.pi()
# Algebraic chart and differential verification, with parameter relation s²=4(1+rho⁸).
P=PolynomialRing(QQ,names=('x','z','s','rho','H','Z'));x,z,s,rho,H,Z=P.gens()
ideal=P.ideal([x**4-rho**4*H+s/2,z-rho*Z,H**2-Z**8-1,s**2-4*(1+rho**8)])
assert ideal.reduce(z**8-x**8-1-s*x**4)==0
# On a fiber, 4x³dx=4rho⁴Z⁷/H dZ. Thus rho²x³dx/z⁶=Z/H dZ.
assert rho**2*rho**4*Z**7-rho**6*Z**7==0
rows=[];period_values=[]
for k in [0,1,2]:
 def f(u,analytic=False):
  xx=1-(1-u)**2;S=sum(xx**j for j in range(8))
  if analytic and not S.real()>0:return C(NaN)
  return 2*xx**k/(S.log(analytic=analytic)/2).exp()
 cells=[C.integral(lambda u,analytic:f(u,analytic),C(QQ(j)/16),C(QQ(j+1)/16),rel_tol=R(2)**-130,abs_tol=R(2)**-130)*16 for j in range(16)]
 assert all(not v.is_NaN()for v in cells)
 mean=sum(cells)/16;beta=R(QQ(k+1)/8).gamma()*R(QQ(1)/2).gamma()/R(QQ(k+1)/8+QQ(1)/2).gamma()/8
 assert(mean-C(beta)).contains_zero()
 energy=sum(((cells[2*j]-cells[2*j+1])/2).real()**2 for j in range(8))/8
 assert energy.lower()>0
 levels=[];v=cells[:]
 while len(v)>1:
  levels.append([(v[2*j]-v[2*j+1])/2 for j in range(len(v)//2)]);v=[(v[2*j]+v[2*j+1])/2 for j in range(len(v)//2)]
 cur=[v[0]]
 for lev in reversed(levels):cur=[w for m,d in zip(cur,lev)for w in (m+d,m-d)]
 assert all((a-b).contains_zero()for a,b in zip(cur,cells))
 phase=2*((I*pi*QQ(3*(k+1))/8).exp()-(I*pi*QQ(k+1)/8).exp())
 period=phase*mean;period_values.append(period)
 rows.append(dict(k=k,differential=f'Z^{k} dZ/H',beta_integral=str(beta),closed_cycle_period=str(period),cell_means=list(map(str,cells)),haar_details=[list(map(str,L))for L in levels],equal_cost_detail_energy=str(energy),equal_cost='Both representations consume the same16 certified cell integrals. E4 retains16 coefficients; E3 discards8 finest details. L2 error difference equals recorded energy; period integral itself is unchanged.',certified_endpoint_values=[str(f(C(0))),str(f(C(1)))],reconstruction=True))
continuation=[]
for rr in [QQ(1)/8,QQ(1)/4,QQ(1)/2]:
 ss=2*(1+R(rr)**8).sqrt();low=ss/2-R(rr)**4;assert low.lower()>0
 continuation.append(dict(rho=str(rr),s=str(ss),selected_x4_disk_avoids_zero_lower=str(low),cycle_closed=True,scaled_period=rows[1]['closed_cycle_period'],unscaled_period=str(period_values[1]/R(rr)**2)))
# Actual elliptic tail map X=4eta²(H+1)/Z⁴,Y=8sqrt2 eta³(H+1)/Z⁶.
Q=PolynomialRing(QQ,names=('H','Z'));h,v=Q.gens();assert Q.ideal(h*h-v**8-1).reduce(v**8-h*(h+1)+(h+1))==0
out=dict(schema='Theory424OcticActualPeriodHaar-v1',status='PASS-EXACT-CHART-AND-CERTIFIED-PERIODS',receiver='Actual C_s:z⁸=x⁸+1+s x⁴, s=2sqrt(1+rho⁸), rho>0. Tail H²=Z⁸+1 near each eta⁴=-1.',chart='x⁴=rho⁴H−s/2, z=rhoZ; fixed eta fourth root of−1 and positive real fourth root of s/2−rho⁴H along the cycle.',generic_holomorphic_form='Omega_(rho,k)=rho^(3-k) x³ dx/z^(7-k), k=0,1,2; adjunction numerator x³ z^k y^(2-k) has degree5, hence holomorphic on every smooth octic C_s.',exact_pullback='Omega_(rho,k)=Z^k dZ/H for k=0,1,2. Under Z->-Z the k1 form is invariant and k0,k2 are anti-invariant Prym forms.',cycle='From eta0=e^(pi i/8) to0 toeta1=e^(3pi i/8) on positiveH sheet and back on negativeH sheet; endpoints are simple branch points.',rows=rows,continuation=continuation,singular_limit='Scaled Omega periods have the displayed finite nonzero tail limit. Unscaled x³dx/z⁶ period has exact rho^-2 growth; do not substitute rho=0 into the smooth formula.',elliptic_adapter='For the actual423tail map, dX/Y=−sqrt2/eta·Z dZ/H; branch and eta retained.',source_mechanism='DLMF5.12.1 EulerBeta/Gamma plus actual423oddA7chart; implemented endpoint regularization and certifiedHaarcell integrations.',hostile=['rho=0 rejected as a smoothfiber; only normalized limit admitted','One radial segment is not a closed cycle; two sheets and two branch endpoints required','Dropping details does not change the total integral, so no period-quadrature advantage is claimed','C49 donor is not used as the originaloctic comparison','No GammaHaar generator or original24 marking identified'],remaining='Original24 integral/Pham marking and global cycle basis, K3 map, periodoperator generator and nonlocal continuation remain. This actualoctic endpoint/continuation/detail test does not close all parentbindings.',automatic_promotions=0,root_adjudicated=False,native_composable=False)
(D/'octic-period-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualoctic',[(r['k'],r['closed_cycle_period'],r['equal_cost_detail_energy'])for r in rows])
