"""Independently derive selected curl coefficients from the original PDE."""
import sympy as S,json
from pathlib import Path
r,y,t=S.symbols('r y t',positive=True);d=S.Function('d')(t);A=S.Function('A')(r,t);B=S.Function('B')(r,t);C=S.Function('C')(r,t)
p=d*r**S.Rational(3,2)*y**3+A*y*y+B*y+C
u=S.diff(p,y)/r;v=-S.diff(p,r)/r
R1=r*(S.diff(u,t)+u*S.diff(u,r)+v*S.diff(u,y))-S.diff(r*S.diff(u,r),r)-r*S.diff(u,y,2)
R2=r*(S.diff(v,t)+u*S.diff(v,r)+v*S.diff(v,y))-S.diff(r*S.diff(v,r),r)-r*S.diff(v,y,2)-(r-1)
# Differentiate polynomial coefficients directly rather than expanding the whole final curl.
R1=S.Poly(S.expand(R1),y);R2=S.Poly(S.expand(R2),y)
q={j:S.simplify(S.diff(R2.nth(j),r)-(j+1)*R1.nth(j+1))for j in [3,4,5]}
assert q[5]==0
m=S.symbols('m');ind=S.factor(q[4].subs(A,r**m).doit());expected=-S.Rational(3,4)*r**(m-S.Rational(5,2))*(2*m-3)*(2*m*m-9*m-1)*d;assert S.simplify(ind-expected)==0
As=S.Function('a')(t)*r**S.Rational(3,2);b1,bp,bm=[S.Function(n)(t)for n in ['b1','bp','bm']]
Bs=-S.Rational(1,2)+S.Rational(2,17)*S.diff(d,t)/d*r*r-S.Rational(3,2)*d*r**S.Rational(7,2)+b1*r**S.Rational(3,2)+bp*r**(2+S.sqrt(17)/2)+bm*r**(2-S.sqrt(17)/2)
assert S.simplify(q[3].subs({A:As,B:Bs}).doit())==0
# Hostile omitted time-dependent forcing fails when d(t) varies.
bad=Bs-S.Rational(2,17)*S.diff(d,t)/d*r*r
assert S.simplify(q[3].subs({A:As,B:bad}).doit())!=0
out=dict(schema='Theory421IndependentPhysicalCurl-v1',status='PASS',q5_zero=True,A_indicial=str(ind),selected_A_and_B_solve_q4_q3=True,time_forcing_hostile_rejected=True,remaining=['q2,q1,q0','other two irrational A modes','d nonzero on radial-time patch','all12 endpoint jets and physical clock'],automatic_promotions=0)
Path(__file__).with_name('physical-independent-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS independently differentiated original momentum equations',flush=True)
