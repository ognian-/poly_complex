"""Fresh bounded independent formulas, not a replay of the original controls."""
from pathlib import Path
import json, hashlib
import sympy as s
out=Path('campaign-code/theory369/review/analytic')
z,w,v1,v2,a1,a2,b1,b2,h,A=s.symbols('z w v1 v2 a1 a2 b1 b2 h A')
W=v1*a2-v2*a1
Wd=v1*b2-v2*b1
F1=v1*Wd-3*a1*W
F2=v2*Wd-3*a2*W
V1=v1; V2=2*w*v2
A1=a1; A2=2*w*a2+2*v2**2
B1=b1; B2=2*w*b2+6*v2*a2
WP=s.expand(V1*A2-V2*A1)
WDP=s.expand(V1*B2-V2*B1)
F1P=s.expand(V1*WDP-3*A1*WP)
F2P=s.expand(V2*WDP-3*A2*WP)
checks=[]
def checked(name, expression, expected, detail=None):
 residual=s.simplify(expression-expected)
 assert residual==0, (name,residual)
 checks.append({'name':name,'status':'PASS','independently_derived':str(expression),'expected':str(expected),'residual':'0','detail':detail})
checked('chain-rule-W-full-square',WP,2*w*W+2*v1*v2**2)
checked('chain-rule-F1-full-square',F1P,2*w*F1+6*v1*v2*W)
checked('chain-rule-F2-full-square',F2P,4*w**2*F2-12*w*v2**2*W-12*v1*v2**4)
curve={w:0,v1:1,v2:1,a1:0,a2:1,b1:0,b2:0}
checked('branch-crossing-F1',F1P.subs(curve),s.Integer(6))
checked('branch-crossing-F2',F2P.subs(curve),s.Integer(-12))
checked('jet-quotient-determinant',s.det(s.diag(2*w,4*w*w)),8*w**3)
# Two-dimensional lattice integral, then signed central multiplicity and j integral.
p,c,n=s.symbols('p c n',positive=True)
lam0=s.pi**2*h*n**2
mesh=4*s.pi*n/h
central_integral=s.expand(2*n*c/mesh*lam0**(1-p)/(p-1))
expected=c*s.pi**(1-2*p)*h**(2-p)*n**(2-2*p)/(2*(p-1))
checked('central-integral-constant',central_integral,expected)
checked('gap-derivative-jump-on-crossing',(s.pi**2-2*s.pi/h**2)+(s.pi**2*h*h+2*s.pi)/h**2,2*s.pi**2)
Scal=-2/h**3; Ric2=12/h**6; Rm2=44/h**6
checked('3D-invariant-reduction',5*Scal**2-2*Ric2+2*Rm2,3*Scal**2+6*Ric2)
checked('a2-integrated',2*s.sqrt(h)*(5*Scal**2-2*Ric2+2*Rm2)/360,s.Rational(7,15)*h**s.Rational(-11,2))
r=s.symbols('r',positive=True)
det_same=1+3*r*r/(1+3*r)**2
det_other=1+3*r*r/(1+r)**2
checked('original-metric-determinant-change',det_other-det_same,12*r**3*(2*r+1)/((r+1)**2*(3*r+1)**2))
# Exact branch entropy and square-root energies are independently expanded.
b=[s.Rational(3,2),s.Rational(3,4),s.Rational(3,4)]
I=sum((x-1)*s.log(x) for x in b)/3
E4=4*(sum(b)/3-(sum(s.sqrt(x) for x in b)/3)**2)
checked('original-branch-entropy-production',I,s.log(2)/6)
checked('original-branch-square-root-energy',E4,2-s.Rational(4,3)*s.sqrt(2))
def pin(path):
 pth=Path(path);data=pth.read_bytes();return {'path':str(pth),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()}
receipt={'schema':'Theory369FreshAnalyticIndependentFormulaChecks-v1','status':'PASS','checks':checks,'check_count':len(checks),'authority':'independently reconstructed exact finite algebra only; analytic proofs separately reviewed','analytic_theorem_proved_by_script':False,'automatic_promotions':0,'input_pins':[pin('campaign-code/theory369/analytic/proof-v1.md'),pin('campaign-code/theory369/analytic/typed-candidates-v2.json'),pin('campaign-code/theory369/integral-history/advisory-proof-v1.md')],'script_pin':pin(__file__)}
(out/'independent-formula-receipt-v1.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
print(json.dumps({'status':'PASS','checks':len(checks),'receipt':str(out/'independent-formula-receipt-v1.json')}))
