"""Fresh symbolic reconstruction; imports no campaign mathematics producer."""
from pathlib import Path
from hashlib import sha256
import importlib.util,json
from itertools import combinations,product
from math import gcd
import sympy as S

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
a,r,x,y,u,X,v,t,z,W,h=S.symbols('a r x y u X v t z W h')
b=1+a*a; D=a*a-1
Q=y*y-x**3+r**4*(r-1)**2*(r-a*a)**2
invs={u:r+a*a/r,X:x/r**2,v:(r-a*a/r)*y/r**3}
target=v*v-(u*u-4*a*a)*(X**3-(u-b)**2)
assert S.factor(target.subs(invs))==S.factor((r-a*a/r)**2*Q/r**6)
assert S.cancel(Q.subs({r:a*a/r,x:a**4*x/r**4,y:-a**6*y/r**6},simultaneous=True)-a**12*Q/r**12)==0
assert S.cancel(S.diff(a*a/r,r)*a**4/r**4/(-a**6/r**6))==1
B=-(u*u-4*a*a)**3*(u-b)**2
assert S.cancel(t**12*B.subs(u,1/t)+t**4*(1-4*a*a*t*t)**3*(1-b*t)**2)==0
assert S.factor(S.discriminant((u-2*a)*(u+2*a)*(u-b),u))==16*a*a*(a-1)**4*(a+1)**4
U=S.Matrix([[0,1],[1,0]]); TY=S.diag(2*U,6*U)
E=S.Matrix([[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,3],[0,0,0,1],[0,0,0,0]])
assert E.T*S.diag(2*U,2*U,2*U)*E==TY
assert gcd(*(int(E[list(ii),:].det())for ii in combinations(range(6),4)))==1
assert TY.det()==144
maxcorr=[max(map(sum,product([0,1],[0,1],[0],[0]))),max(map(sum,product([0],[0],[0,S.Rational(2,3)],[0,S.Rational(4,3)])))]
assert maxcorr==[2,2]
sextic=(t**3+(a-1)**2)*(t**3+(a+1)**2)
assert S.factor(S.discriminant(sextic,t))==2985984*a**6*(a-1)**4*(a+1)**4
quartic_discriminants=[]
for eps in (1,-1):
 quartic=(x+2*eps)*(x**3-3*x+2*h)
 eq=S.together((W*(z+eps)/z**2)**2-quartic.subs(x,z+1/z)).as_numer_denom()[0]
 assert S.rem(eq,W*W-z**6-2*h*z**3-1,W)==0
 assert S.cancel(S.diff(z+1/z,z)/(W*(z+eps)/z**2))==(z-eps)/W
 quartic_discriminants.append(str(S.factor(S.discriminant(quartic,x).subs(h,b/D))))
rhs=x**3+9*x**2-24*x/D+16/D**2
assert S.factor((-3*x+4/D)**2-rhs)==-x**3

# Probe the submitted service after independently reconstructing the mathematics.
p=ROOT/'campaign-code/theory438/root/k3/kummer_quotient_checker_v1.py'
spec=importlib.util.spec_from_file_location('reviewed_k3',p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
base=dict(schema='Theory438KummerQuotientRequest-v1',a='7/4',mode='nonisogenous-kummer',automatic_promotions=0)
positive=m.run(base);assert positive['written_theorem_application']['actual_integral_pushforward_index']==1
hostiles=[{'a':'0'},{'a':'1'},{'a':'-1'},{'a':'3'},{'a':False},{'quotient_degree':True},{'automatic_promotions':False},{'expected_target_gram':[[0,1,0,0],[1,0,0,0],[0,0,0,3],[0,0,3,0]]}]
for delta in hostiles:
 try:m.run({**base,**delta})
 except (ValueError,TypeError):pass
 else:raise AssertionError(delta)
assert m.run({**base,'a':'3','mode':'equation-fibres'})['written_theorem_application']is None
out=dict(schema='Theory438FreshK3ReviewArithmetic-v1',status='PASS',automatic_promotions=0,
 independent_checks=['literal quotient invariants from Q','involution and symplectic form','infinity and branch discriminant','primitive scaled lattice embedding','prime-specific height maxima','genus2 discriminant','both elliptic quotient equations and differential pullbacks','order3 tangent identity'],
 changed_parameter='7/4',hostile_rejections=len(hostiles),quartic_discriminants=quartic_discriminants,
 source_scope='Written geometric proof and visually read Morrison criterion reviewed separately; these symbolic checks do not prove them.',
 inputs=[dict(path=str(p.relative_to(ROOT)),sha256=sha256(p.read_bytes()).hexdigest())])
(HERE/'independent-k3-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
