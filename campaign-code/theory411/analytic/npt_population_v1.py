"""A population direction at the actual54-state near-PPT-boundary receiver."""
from pathlib import Path
import json
D=Path(__file__).resolve().parent
src=Path('campaign-code/theory410/analytic/npt_boundary_v1.py').read_text()
ns={'__file__':str(D/'npt_population_v1.py')}
exec(src[:src.index('P=PolynomialRing')],ns)
QQ,AA,R,matrix,As,spectral,q,lam,enc=[ns[k]for k in ['QQ','AA','R','matrix','As','spectral','q','lam','enc']]
amp=QQ(821)/1000
base=[]
for row in As:
 base.append([matrix.diagonal(AA,A.diagonal())+amp*(A-matrix.diagonal(AA,A.diagonal()))for A in row])
def calc(delta,derivative=False):
 scales=[1+delta/q,1-delta/(1-q)];ds=[1/q,-1/(1-q)]
 arr=[[scales[r]*A for A in base[r]]for r in range(2)]
 ent=R(0);prod=R(0);de=R(0);dp=R(0)
 for r in range(2):
  for k,A in enumerate(arr[r]):
   I=matrix.identity(R,A.nrows());log=spectral(A,matrix.identity(AA,A.nrows()))[0]+R(QQ(27)/(q if r==0 else 1-q)).log()*I
   B=A.change_ring(R);sigr=q if r==0 else 1-q
   G=lam*(B-matrix.diagonal(R,B.diagonal()))+B-R(sigr)*(arr[0][k]+arr[1][k]).change_ring(R)
   ent+=(B*log).trace();prod+=(G*log).trace()
   if derivative:
    Ap=(ds[r]*base[r][k]).change_ring(R)
    Gp=lam*(Ap-matrix.diagonal(R,Ap.diagonal()))+Ap-R(sigr)*(ds[0]*base[0][k]+ds[1]*base[1][k]).change_ring(R)
    lp=R(ds[r]/scales[r])
    de+=(Ap*log).trace()+lp*B.trace();dp+=(Gp*log).trace()+lp*G.trace()
 return ent,prod,(dp*ent-prod*de)/(ent*ent)
e,p,g=calc(QQ(0),True)
assert not g.contains_zero()
step=-QQ(1)/10000 if g.lower()>0 else QQ(1)/10000
ee,pp,_=calc(step)
assert (p/e-pp/ee).lower()>0
out=dict(schema='Theory411NPTPopulationDirection-v1',status='PASS',automatic_promotions=0,
 receiver='Actual54state six-corner center after dephasing amplitude821/1000, original reference q2/5 lambda17/10, constant over literalL81.',
 variation='Scale corner0 by1+delta/q and corner1 by1-delta/(1-q); keep the reference reset weights q fixed. Total trace1 and positivity hold for -q<delta<1-q.',
 NPT_guard='Amplitude821/1000 exceeds the inherited certified first-corner PPT threshold .82065522. Positive scalar corner rescaling preserves that negative partial-transpose eigenvalue.',
 gradient_ball=str(g),chosen_delta=str(step),old_quotient_ball=str(p/e),new_quotient_ball=str(pp/ee),strict_improvement_ball=str(p/e-pp/ee),
 new_result='The near-boundary point is not stationary in the population direction. A changed positive NPT state strictly decreases the full reset/pinching entropy quotient with the same reference generator.',
 guards=['The dephasing boundary curve is not a global constrained minimizer certificate.','This is one additional population direction, not the unrestricted54state global optimum.','Original smooth angular metric and physical-clock identification remain.'],native_composable=False)
(D/'npt-population-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS changedNPT population step with strict certified improvement')
