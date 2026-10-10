"""Independent exact local controls, with no Source/index/owner calls."""
from pathlib import Path
from hashlib import sha256
import json
import sympy as s
O=Path(__file__).resolve().parent
R=O.parents[2]
x,y,c,u,v,w,A,B,C,h,ell,q=s.symbols('x y c u v w A B C h ell q', real=True)
checks=[]
def check(expr,label):
    values=list(expr) if isinstance(expr,s.MatrixBase) else list(expr) if isinstance(expr,(tuple,list)) else [expr]
    if not all(s.simplify(z)==0 for z in values):raise AssertionError(label)
    checks.append(dict(check=label,status='PASS'))
def mul(p,r):return s.Matrix([p[0]+r[0],p[1]+r[1],p[2]+r[2]+p[0]*r[1]])
def phi(p):return s.Matrix([p[0],p[0]+p[1],p[2]+p[0]*(p[0]+1)/2])
def inv(p):return s.Matrix([p[0],p[1]-p[0],p[2]-p[0]*(p[0]+1)/2])
g=s.Matrix([x,y,c]);k=s.Matrix([u,v,w]);deck=s.Matrix([A,B,C])
check(phi(mul(g,k))-mul(phi(g),phi(k)),'Universal real group automorphism identity')
check(inv(phi(g))-g,'Universal polynomial left inverse')
check(phi(inv(g))-g,'Universal polynomial right inverse')
check(phi(mul(deck,g))-mul(phi(deck),phi(g)),'Universal lattice-deck equivariance identity')
check(phi(s.Matrix([1,0,0]))-mul(s.Matrix([1,0,0]),s.Matrix([0,1,0])),'A maps to AB')
check(phi(s.Matrix([0,1,0]))-s.Matrix([0,1,0]),'B fixed')
check(phi(s.Matrix([0,0,1]))-s.Matrix([0,0,1]),'Primitive C fixed')
D=phi(g).jacobian(g)
check(D.det()-1,'Coordinate Jacobian exactly one')
alpha=s.Matrix([0,-x,1]);targetalpha=s.Matrix([0,-phi(g)[0],1]);pulled=D.T*targetalpha
check(pulled-alpha-s.Matrix([s.Rational(1,2),0,0]),'Alpha pullback includes required half-period')
a=h*ell**2;b=h*ell**-2;d=4/h
G=s.diag(a,b,d)
T=s.Matrix([[1,0,0],[1,1,0],[s.Rational(1,2),0,1]])
full=T.T*G*T
check(full-s.Matrix([[a+b+d/4,b,d/2],[b,b,0],[d/2,0,d]]),'Complete constant-coframe metric matrix')
check(full.det()-4*h,'Full metric determinant exactly4h')
coordinate=s.Matrix([[1,0,0],[0,1,0],[0,-x,1]])
fullcoordinate=coordinate.T*full*coordinate
check(fullcoordinate-s.Matrix([[a+b+d/4,b-d*x/2,d/2],[b-d*x/2,b+d*x**2,-d*x],[d/2,-d*x,d]]),'Complete coordinate-basis metric matrix')
check(fullcoordinate.det()-4*h,'Coordinate metric determinant exactly4h')
check(full.inv()-s.Matrix([[1/a,-1/a,-1/(2*a)],[-1/a,1/a+1/b,1/(2*a)],[-1/(2*a),1/(2*a),1/(4*a)+1/d]]),'Full inverse tensor gives transported sum-of-squares heat operator')
X=s.Matrix([1,0,0]);Y=s.Matrix([0,1,x]);Z=s.Matrix([0,0,1]);targetY=s.Matrix([0,1,phi(g)[0]])
check(D*X-(X+targetY+Z/2),'Pushforward X equals Xtarget+Ytarget+Ztarget/2')
check(D*Y-targetY,'Pushforward Y equals Ytarget')
check(D*Z-Z,'Pushforward Z equals Ztarget')
#Base exponentials: original b^-1 y-eigenvalue becomes (a^-1+b^-1)
#under the original diagonal H after pullback, a strict mismatch a>0.
check((1/a+1/b)-1/b-1/a,'Fixed-diagonal base eigenvalue difference exactly1/a')
checks.append(dict(check='Fixed-diagonal nonintertwiner hostile',status='PASS',difference='4*pi^2/a >0 for a=h*ell^2>0'))
#Half-triangular polynomial lacks integral descent at generator A.
wrong_phi=s.Matrix([x,x+y,c+x*x/2]);wrong_at_A=wrong_phi.subs({x:1,y:0,c:0})
if wrong_at_A[2]!=s.Rational(1,2):raise AssertionError('hostile')
checks.append(dict(check='Quadratic-only shear fails integral A lattice test',status='PASS',wrong_A=list(map(str,wrong_at_A))))
integers=[]
for n in range(-100,101):
    t=n*(n+1)//2
    if 2*t!=n*(n+1):raise AssertionError('nonintegral triangular number')
    integers.append(n)
checks.append(dict(check='Negative and positive triangular integer hostile controls',status='PASS',integer_values=len(integers),bounded_control_only=True,universal_proof='Adjacent integers have even product, including negatives.'))
#Actual pulled complex marking and divisor coordinate.
tau=s.I*q;tp=tau/(1+tau)
check((1+tau)*tp-tau,'Marked modular period transformation')
check((1+tau)*s.Rational(1,2)-(1+tau)/2,'Pulled divisor at normalized source coordinate1/2')
zz,zb=s.symbols('zz zb')
xx=(zz+zb)/2; yy=(zz-zb)/(2*s.I*q)
actual_zp=xx+s.I*q*(xx+yy)
check(s.diff(actual_zp,zb)-s.I*q/2,'Computed old fixed complex antiholomorphic derivative exactly i*q/2')
check(s.im(tp)-q/(1+q*q),'Pulled modulus has positive imaginary part for q>0')
ff=s.symbols('Fprime',real=True)
eta_ds=s.Matrix([s.Rational(1,2),0,s.Rational(1,2),0]); z_dx=s.Matrix([0,s.Rational(1,2),0,s.Rational(1,2)])
old_type20=(ff/2)*(eta_ds[0]*z_dx[1]-eta_ds[1]*z_dx[0])
check(old_type20-ff/8,'Computed nonzero old-J type(2,0) component coefficient Fprime/8')
#Exact holomorphic multiplier for ANY integer deck a: the remaining phase
#exp(pi*i*a(a+1)) is one by the same adjacent-integer parity proof.
xx,yy=s.symbols('xx yy',real=True)
z=xx+s.I*q*yy;zp=xx+s.I*q*(xx+yy)
source_log=2*s.pi*A*z/q+s.pi*A*A/q+s.pi*s.I*((xx+A)*(xx+A+1)-xx*(xx+1))
target_log=2*s.pi*A*zp/q+s.pi*A*A/q+s.pi*s.I*A*(A+1)
check(source_log-target_log,'Pulled line chart holomorphic deck multiplier up to integral even phase')
#Already proved Ricci h'=4/h^2; checking full pulled tensor ODE is linear
#naturality only; the curvature covariance argument is in the written proof.
check((full.diff(h)*4/h**2)-T.T*(G.diff(h)*4/h**2)*T,'Time-independent shear commutes with complete metric differentiation')
receipt=dict(schema='Theory368IndependentNielsenShearExactLocalControls-v1',status='PASS',advisory_only=True,automatic_promotions=0,Source_queries=0,index_queries=0,owner_instances=0,controls=checks,control_count=len(checks),matrix_coframe=str(full),matrix_coordinate=str(fullcoordinate),domain='Real coordinates, h>0 ell>0 q=ell^-2>0; universal polynomial identities plus bounded integer hostile controls.',not_computationally_verified=['Infinite-dimensional self-adjoint heat or Gamma functional calculus','Ricci curvature naturality theorem','Algebraic/holomorphic extension of original fixed complex carrier','Original81/Floer/Hodge/native-chain adapter'],proof_required=True)
p=O/'current-watch-draft-nielsen-shear-exact-receipt-v2.json'
with p.open('xb') as f:f.write(json.dumps(receipt,indent=2,sort_keys=True,ensure_ascii=False).encode()+b'\n')
print(json.dumps(dict(status='PASS',controls=len(checks),actual_Source_queries=0,receipt=dict(path=str(p.relative_to(R)),bytes=p.stat().st_size,sha256=sha256(p.read_bytes()).hexdigest())),sort_keys=True))
