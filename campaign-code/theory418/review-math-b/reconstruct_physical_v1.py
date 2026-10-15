import sympy as s,json
from pathlib import Path
r,y,t=s.symbols('r y t',positive=True);A=s.Function('a')(r,t);D=s.Function('D')(t);B=s.Function('B')(r,t);C=s.Function('C')(r,t)
# Independent scalar momentum and vorticity expansion, pressure removed after prescribed force insertion.
def momentum_curl(psi):
 u=s.diff(psi,y)/r;v=-s.diff(psi,r)/r
 mr=r*(s.diff(u,t)+u*s.diff(u,r)+v*s.diff(u,y))-s.diff(r*s.diff(u,r),r)-r*s.diff(u,y,2)
 my=r*(s.diff(v,t)+u*s.diff(v,r)+v*s.diff(v,y))-s.diff(r*s.diff(v,r),r)-r*s.diff(v,y,2)-(r-1)
 return s.expand(s.diff(my,r)-s.diff(mr,y))
expr=momentum_curl(D*y**3+A*y**2+B*y+C);q4=s.factor(expr.coeff(y,4));expected=-3*D*(r*r*s.diff(A,r,3)-2*r*s.diff(A,r,2)+2*s.diff(A,r))/r**3
assert s.simplify(q4-expected)==0
k=s.symbols('k',integer=True);indicial=s.factor((r*r*s.diff(r**k,r,3)-2*r*s.diff(r**k,r,2)+2*s.diff(r**k,r))/r**(k-1));assert indicial==k*(k-2)*(k-3)
a0,a2,a3=[s.Function('a'+str(i))(t)for i in [0,2,3]]
q3=s.expand(expr.coeff(y,3).subs(A,a0+a2*r**2+a3*r**3).doit());bpart=-3*D*(r*r*s.diff(B,r,3)-2*r*s.diff(B,r,2)+2*s.diff(B,r))/r**3
forcing=s.expand(q3-bpart);assert forcing==36*r*r*a3*a3+36*r*a2*a3+8*a2*a2+36*D*D/r**2
# Every monomial B=r^m maps to exponent m-4; only m=2 reaches -2 but its multiplier vanishes.
m=s.symbols('m');symbol=s.factor(bpart.subs(B,r**m).doit()/r**(m-4));assert symbol==-3*D*m*(m-2)*(m-3)
nonpoly=s.simplify(bpart.subs(B,r*r*s.log(r)).doit());assert nonpoly==6*D/r**2
# This actual logarithmic term cancels the resonant forcing. It does not solve lower equations.
assert s.simplify(bpart.subs(B,-6*D*r*r*s.log(r)).doit()+36*D*D/r**2)==0
out={'schema':'Theory418IndependentPhysicalReview-v1','status':'PASS-EXACT-CUBIC-POLYNOMIAL-OBSTRUCTION','automatic_promotions':0,'q4':str(q4),'Euler_roots':[0,2,3],'q3':str(q3),'B_monomial_symbol':str(symbol),'unavoidable_polynomial_resonance':str(36*D*D/r**2),'nonpolynomial_hostile':'B=-6D r² log(r) cancels this one resonance, proving the polynomial guard is essential; lower equations unresolved.','uniform_scope':'Any finite radial polynomial degree, exact y-degree3, smooth time dependence, original density r and fixed force.','no_general_flow_obstruction':True}
Path(__file__).with_name('independent-physical-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS physical cubic polynomial no-go and logarithmic guard')
