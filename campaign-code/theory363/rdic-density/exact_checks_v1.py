"""Independent exact shadows of new written families; no analytic promotion."""
import json, itertools, pathlib, sympy as S
P=pathlib.Path(__file__).resolve().parent
checks=[]
def record(name,condition,detail):
 assert condition, name
 checks.append(dict(id=name,passed=True,detail=detail,authority='finite exact computational shadow'))
x,y,z,a,b,R,T=S.symbols('x y z a b R T',real=True)
I=S.I
sig1=S.Matrix([[0,1],[1,0]]);sig2=S.Matrix([[0,-I],[I,0]]);sig3=S.diag(1,-1)
V1=x*sig1;V2=y*sig2;V=a*V1+b*V2
record('mixed-pauli-square',S.simplify(V*V-(a*a*x*x+b*b*y*y)*S.eye(2))==S.zeros(2),'exact pointwise square; smooth elliptic producer is written separately')
record('mixed-pauli-noncommutator',S.simplify(V1*V2-V2*V1-2*I*x*y*sig3)==S.zeros(2),'nonzero when xy is nonzero; analytic unique continuation not computed')
r1,r2,G=S.symbols('r1 r2 G');lv=r1*a*V1+r2*b*V2
record('mixed-production-trace',S.simplify(S.trace(lv*V)/2-(r1*a*a*x*x+r2*b*b*y*y))==0,'normalized ancillary trace removes crossed tangent products')
d=S.symbols('d');radialG=S.atanh(d)/d;radialB=(1/(1-d*d)-radialG)/(d*d)
record('bkm-removable-limit',S.limit(radialB,d,0)==S.Rational(2,3),'exact second radial coefficient at zero')
record('bkm-positive-series',[1-S.Rational(1,2*n+1)>0 for n in range(1,12)]==[True]*11,'eleven exact coefficient checks accompany all-n positivity written proof')
J=S.ones(3);L3=3*S.eye(3)-J;pz=J/3+(S.eye(3)-J/3)*z
record('deck-c3-projections',J*J==3*J and L3*(J/3)==S.zeros(3) and L3*(S.eye(3)-J/3)==3*(S.eye(3)-J/3),'C3 weights are (1+2z)/3 and (1-z)/3')
weights=[(1+2*z)/3,(1-z)/3,(1-z)/3];walk=[S.prod(c) for c in itertools.product(weights,repeat=4)]
record('deck-four-state-normalization',S.simplify(sum(walk)-1)==0,'all81 actual conjugation weights sum to one')
record('deck-uniform-minorization-polynomial',S.expand(81*((1-z)/3)**4)==S.expand((1-z)**4),'for0<z<1 minimum weight is b^4; comparison is written')
record('small-time-majorant',S.Rational(1,2)*3**4==S.Rational(81,2),'eta<=1, delta<=(3qt)^4, k<=1/(2t) produce81q^4t^3/2')
ks=[(1,0,0),(0,1,0),(0,0,1),(1,1,0),(0,1,1),(1,0,1),(1,2,2),(-4,-5,-5)]
add=lambda vs:tuple(sum(v[j] for v in vs) for j in range(3))
det=lambda vs:S.Matrix(vs).det()
D=[det(ks[:3]),det([add(ks[:3]),ks[3],ks[4]]),det(ks[5:])]
record('nambu-balanced-frequencies',add(ks)==(0,0,0),'all eight literal frequencies sum to zero')
proper=[tuple(i for i in range(8) if mask>>i&1) for mask in range(1,255)]
record('nambu-no-proper-zero-subset',all(add([ks[i] for i in q])!=(0,0,0) for q in proper),'all254 proper nonempty subsets checked')
record('nambu-nine-order-coefficient',D==[1,1,3] and I**9*S.prod(D)==3*I,'exact3i(2pi)^9 N^9 coefficient; printed maximum degree6 is source/written comparison')
def bracket(fs,mu=1):return S.det(S.Matrix([[S.diff(f,t) for t in (x,y,z)] for f in fs]))/mu
f=[x,y,x*z,y,z,x,y,z];inner=bracket(f[:3]);outer=bracket([inner,*f[3:5]]);last=bracket(f[5:])
record('nambu-local-second-jet-witness',inner==x and outer==1 and last==1,'local integrand1; first-jet f3=0 instead yields0')
record('nambu-first-jet-hostile',bracket([bracket([x,y,0]),y,z])*last==0,'deleting the xz second derivative destroys the actual value')
rr=S.symbols('rr',integer=True,nonnegative=True)
record('same-precision-derivative-hostile',S.diff(x**4,x)==4*x**3,'zero class x^4 in J3 differentiates to nonzero4x^3; D must consume precision')
q=S.symbols('q');aux=q*(2+x)-1
record('jet-division-auxiliary-jacobian',S.diff(aux,q)==2+x,'retained nonzero density denominator is the auxiliary determinant')
invjac=S.Matrix([[S.diff(R*T,R),S.diff(R*T,T)],[S.diff(R*(1-T),R),S.diff(R*(1-T),T)]]).det()
record('gamma-radial-angular-jacobian',invjac==-R,'inverse orientation sign is negative; absolute volume Jacobian R')
v=S.symbols('v',positive=True);density=2*(S.exp(-v)-S.exp(-2*v))
record('selected-gamma-normalized',S.integrate(density,(v,0,S.oo))==1,'a=s=1 actual conditioned maximum law')
record('selected-gamma-first-moment',S.integrate(v*density,(v,0,S.oo))==S.Rational(3,2),'unconditionedGamma mean1 and selectedU mean1/2 differ')
record('selected-gamma-second-moment',S.integrate(v*v*density,(v,0,S.oo))==S.Rational(7,2),'actual selectedV all positive moments finite')
zeta=S.symbols('zeta');mell=2*S.gamma(zeta+1)*(1-2**(-zeta-1))
record('selected-gamma-mellin-pole-cancellation',S.limit(mell,zeta,-1)==2*S.log(2),'literal strip Re(z)>-2; removable gamma pole at z=-1')
H=v/(S.exp(v)-1);drift=1-v+H
record('selected-gamma-Stein-logderivative',S.simplify(S.diff(v*density,v)/density-drift)==0,'integration by parts gives expectation identity')
record('selected-gamma-pointwise-hostile',S.simplify(drift.subs(v,S.log(2)))==1,'constant-test pointwise coefficient nonzero despite zero expectation')
L0,L1,Lt,Lt1,p0,p1,u=S.symbols('L0 L1 Lt Lt1 p0 p1 u')
lsel=(Lt-Lt1)/(1-L1)
record('original-selected-Laplace-normalization',S.simplify(lsel.subs({Lt:1,Lt1:L1})-1)==0,'actual law weight1-exp(-x); not a beta angular law')
record('original-selected-tilted-derivative',S.simplify(-((-u*p0*Lt)-(-u*p1*Lt1))/(1-L1)-u*(p0*Lt-p1*Lt1)/(1-L1))==0,'positive t derivative retains original Psi prime terms')
phi,w0,wshift,Z=S.symbols('phi w0 wshift Z',nonzero=True)
record('selected-jump-measure-cancellation',S.simplify((w0/Z)*(wshift/w0)*phi-wshift*phi/Z)==0,'selected receiver cancels near-zero weight denominator; integrability remains written')
n,scale=S.symbols('n scale',positive=True)
record('ricci-volume-scale-cancellation',S.simplify(scale**(-n/2)*scale**(n/2))==1,'shrinker source requires both volume and conjugate-kernel scales')
result={'schema':'Theory363RDICDensityExactReceipt-v1','automatic_promotions':0,'checks':checks,'analytic_proofs_computed':False,'elliptic_eigenfunction_or_heat_kernel_numerically_produced':False,'passed':len(checks)}
(P/'exact-receipt-v1.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'passed':len(checks),'automatic_promotions':0}))
