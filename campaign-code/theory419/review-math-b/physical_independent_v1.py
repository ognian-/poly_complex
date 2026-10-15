"""Independent conservative-momentum curl reconstruction on two restricted branches."""
import sympy as s,json
from pathlib import Path
Dout=Path(__file__).parent
r,y,t=s.symbols('r y t',positive=True)
def curl(psi):
    u=[s.diff(psi,y)/r,-s.diff(psi,r)/r]
    R=[]
    for i in range(2):
        # Conservative flux form agrees with the producer's convective form because div(r u)=0.
        z=r*s.diff(u[i],t)+s.diff(r*u[i]*u[0],r)+s.diff(r*u[i]*u[1],y)
        z-=s.diff(r*s.diff(u[i],r),r)+s.diff(r*s.diff(u[i],y),y)
        if i==1:z-=r-1
        R.append(z)
    assert s.simplify(s.diff(r*u[0],r)+s.diff(r*u[1],y))==0
    return s.expand(s.diff(R[1],r)-s.diff(R[0],y))
D=s.Function('D')(t);b0,b2,b3=[s.Function('b'+str(j))(t) for j in (0,2,3)];C=s.Function('C')(r,t)
B=-6*D*r*r*s.log(r)+b0+b2*r*r+b3*r**3
q=curl(D*y**3+B*y+C)
assert s.simplify(q.coeff(y,3))==0
assert s.simplify(q.coeff(y,1).coeff(s.log(r),2)-144*D*D)==0
assert not q.coeff(y,1).has(C)
Df=s.symbols('D0',nonzero=True);B1,B2,B3,K1,K2,K3=s.symbols('B1 B2 B3 K1 K2 K3')
B=B1*r**s.Rational(3,2)+B2*r**(2-s.sqrt(17)/2)+B3*r**(2+s.sqrt(17)/2)-s.Rational(3,2)*Df*r**s.Rational(7,2)-s.Rational(1,2)
C=K1+K2*r**s.Rational(3,2)+K3*r**s.Rational(7,2)
q=curl(Df*r**s.Rational(3,2)*y**3+B*y+C)
assert s.simplify(q.coeff(y,3))==0 and s.simplify(q.coeff(y,2))==0
coeffs={}
for term in s.expand(q.coeff(y,1)).args:
    term=s.powsimp(term,force=True);power=term.as_powers_dict().get(r,s.Integer(0))
    coeffs[power]=s.simplify(coeffs.get(power,0)+term/r**power)
assert s.simplify(coeffs[s.Integer(3)]-27*Df**2)==0
assert all(not z.has(r) for z in coeffs.values())
out={'schema':'Theory419IndependentPhysicalCurlReview-v1','status':'PASS','automatic_promotions':0,'independent_conservative_flux_construction':True,'log_branch_uncancellable_coefficient':'144 D(t)^2 log(r)^2','fractional_stationary_branch_uncancellable_coefficient':'27 D0^2 r^3','fractional_distinct_powers':[str(k) for k,v in coeffs.items() if v!=0],'scope':'Original rho=r and force(0,r-1); zero quadratic-y coefficient. The fractional branch additionally has stationary leading D0*r^(3/2). No exclusion of the full nonzero quadratic-y or time-dependent fractional families.'}
(Dout/'physical-independent-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS independent conservative-momentum curl and two restricted obstructions')
