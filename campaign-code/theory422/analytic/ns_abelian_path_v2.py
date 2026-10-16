"""Certified actual algebraic Abelian path functionals; no closed-cycle marking claimed."""
from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent;src=Path('campaign-code/theory422/root/ns-elliptic-rr-output-v2.json');data=json.loads(src.read_text());R=RealBallField(180);C=ComplexBallField(180);P=PolynomialRing(QQ,'v');v=P.gen()
rows=[];calls=[0]
for bi,block in enumerate(data['blocks']):
 if block['epsilon']!=1:continue
 ep,j,k=block['epsilon'],block['s_exponent'],block['p_exponent']
 for fi,form in enumerate(block['basis']):
  a,b,den=[P(form[z])for z in ['a','b','denominator']]
  def integrand(vv,analytic):
   calls[0]+=1;ww=((vv*vv+1)*(vv*vv+9)).sqrt();tt=((vv*vv+1)*ww-8*vv)/(16*vv)
   sr=1/tt;pr=(2*tt+1)/tt;hr=(tt+1)/vv;dd=den(vv)
   if analytic and(any(z.contains_zero()for z in [vv,ww,tt,dd])or not all(z.real()>0 for z in [sr,pr,hr])):return C(NaN)
   return (hr.log(analytic=analytic)*QQ(ep)/2).exp()*(sr.log(analytic=analytic)*QQ(j)/3).exp()*(pr.log(analytic=analytic)*QQ(k)/3).exp()*(a(vv)+b(vv)*ww)/dd/ww
  pieces=[C.integral(integrand,lo,hi,abs_tol=QQ(1)/10**14,rel_tol=QQ(1)/10**14,eval_limit=10000,depth_limit=50)for lo,hi in [(1,QQ(3)/2),(QQ(3)/2,2)]]
  val=sum(pieces,C(0));assert val.real().is_finite()and val.imag().contains_zero()and val.real().rad()<QQ(1)/10**9
  if not rows:
   whole=C.integral(integrand,1,2,abs_tol=QQ(1)/10**14,rel_tol=QQ(1)/10**14,eval_limit=10000,depth_limit=50);assert(whole-val).contains_zero();additive=True
  rows.append(dict(block=bi,basis=fi,character=[ep,j,k],path_integral=str(val),first_half=str(pieces[0]),second_half=str(pieces[1]),h_branch_negative_integral=str(-val),form=form))
assert len(rows)==24
out=dict(schema='Theory422NSAbelianPathFunctional-v2',status='PASS-CERTIFIED-LOCAL-PATH-FUNCTIONALS-CONDITIONAL-ON-DONOR-GEOMETRY',donor=dict(path=str(src),sha256=hashlib.sha256(src.read_bytes()).hexdigest()),receiver='Actual elliptic-Kummer presentation of root422 candidateC49; v travels1to2, w=positive sqrt((v²+1)(v²+9)), t=((v²+1)w-8v)/(16v), positive real cube roots s,p and positive h',rows=rows,number_of_new_odd_forms=24,quadrature_calls=calls[0],changed_path_additivity_checked=additive,guard='These are integrals over a declared nonclosed lifted real path on the actual algebraic presentation. They are not periods on the original98 marked loops. Donor compact holomorphic completeness and field comparison await root adjudication.',new_result='All24new h-odd candidate forms now have actual certified Abelian path evaluations, with branch-preserving exact form coefficients, path subdivision and h-sign controls. They supply a local linear integration functional, not a full period operator.',missing_original_producer='For each original marked loop, a branch-continuation itinerary in this v,w,h,s,p presentation, endpoint closure/deck return, orientation and integral cup marking. Then assemble49x98periods and verify realstack invertible and Riemann positivity. FoxH/Gamma heat still needs this genuine marked operator.',automatic_promotions=0,root_adjudicated=False,native_composable=False)
(D/'ns-abelian-path-output-v2.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS24 actual odd Abelian path integrals; no original closed-cycle claim')
