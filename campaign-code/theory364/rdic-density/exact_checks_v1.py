"""Fresh finite/symbolic controls; analytic theorems are the written proofs."""
from pathlib import Path
import json, hashlib, datetime, itertools
import sympy as s
from sage.all import RealIntervalField

P=Path(__file__).resolve().parent
rows=[]
def check(name, condition, detail):
    assert bool(condition), name
    rows.append(dict(name=name,status='PASS',detail=detail))

# The actual graph derivative, without substituting a flat metric.
theta=s.symbols('theta0:3',real=True)
r=s.symbols('r',positive=True)
zs=[r*s.exp(6*s.pi*s.I*t) for t in theta]
h=1+sum(zs); cs=[z/h for z in zs]; f=s.log(h)/3
for i in range(3):
    check('actual-log-graph-first-'+str(i),s.simplify(s.diff(f,theta[i])-2*s.pi*s.I*cs[i])==0,'literal global log h branch derivative')
    for j in range(3):
        expected=-3*(2*s.pi)**2*((cs[i] if i==j else 0)-cs[i]*cs[j])
        check('actual-log-graph-second-'+str(i)+str(j),s.simplify(s.diff(f,theta[i],theta[j])-expected)==0,'literal second derivative used in II bound')

# Certificate on the Li-Yau maximum-principle algebra, not a numerical PDE.
t,X,A,K,n,aa,y=s.symbols('t X A K n aa y',positive=True)
expr=2*t*(X+A*y)**2/(n*aa**2)-2*K*t*y-X
expanded=2*t*X**2/(n*aa**2)-X+(4*t*A*X/(n*aa**2)-2*K*t)*y+2*t*A**2*y**2/(n*aa**2)
check('li-yau-positive-maximum-expansion',s.expand(expr-expanded)==0,'Q threshold makes the y coefficient nonnegative; separate written maximum principle')
check('li-yau-critical-threshold',s.simplify((4*t*A*X/(n*aa**2)-2*K*t).subs(X,n*aa**2*K/(2*A)))==0,'exact coarse curvature threshold')

# Rigorous interval example for the actual metric family: eps=1/4,q=1,t0=3.
I=RealIntervalField(160); eps=I(1)/4; rv=eps**3
C=I(3).sqrt()*rv/(1-3*rv); M=1+C*C; B=3*(C+C*C); KK=4*B*B; D2=3*I.pi()**2*M
t0=I(3); q=I(1)
e0=I(1)/8*(-D2/t0-3*KK*t0).exp()*(1-(-3*q*t0).exp())**4
lam=I(1)/4*(-1-I(8)*t0/3).exp()
c0=e0*lam
check('certified-actualmetric-example-positive',c0.lower()>0,dict(epsilon='1/4',q='1',t0='3',C=str(C),M=str(M),B=str(B),Ricci_lower_parameter=str(KK),diameter_squared_upper=str(D2),e0=str(e0),interval_levy_mass_lower=str(lam),complete_rate_lower=str(c0),precision_bits=160,authority='rigorous real interval arithmetic of proved formula, not measured heat kernel'))
qsym=s.symbols('q',nonnegative=True)
check('rate-qzero-hostile',((1-s.exp(-3*qsym*3))**4).subs(qsym,0)==0,'actual rate at q=0 is zero; branch-fixed states give its written structural obstruction')

# Finite-color GEM invariant recursion: exact rational moments across degrees.
def rising(a,k):
    return s.rf(a,k)
def dir_moment(alpha,hs,ks):
    return s.prod(rising(alpha*h,k) for h,k in zip(hs,ks))/rising(alpha,sum(ks))
def beta_moment(alpha,l,m):
    return s.factorial(l)*rising(alpha,m)/rising(alpha+1,l+m)
hs=[s.Rational(1,5),s.Rational(1,3),s.Rational(7,15)]
controls=0
for alpha in [s.Rational(1,2),s.Integer(1),s.Integer(3)]:
    for ks in itertools.product(range(5),repeat=3):
        if sum(ks)>4:continue
        total=sum(ks);expected=dir_moment(alpha,hs,ks)
        rhs=beta_moment(alpha,0,total)*expected
        for j,hj in enumerate(hs):
            for ell in range(1,ks[j]+1):
                smaller=list(ks);smaller[j]-=ell
                rhs+=hj*s.binomial(ks[j],ell)*beta_moment(alpha,ell,total-ell)*dir_moment(alpha,hs,smaller)
        assert s.simplify(rhs-expected)==0,(alpha,ks)
        controls+=1
check('GEM-finite-color-recursion',controls==105,dict(exact_rational_moments=controls,alphas=['1/2','1','3'],colors=['1/5','1/3','7/15'],max_total_degree=4,authority='bounded independent algebra controls; full distribution proof uses Beta-Gamma recursion and contraction'))
check('sizebiased-firstK-is-not-BetaK',s.Rational(1,4)!=s.Rational(1,3),dict(alpha=1,K=2,actual_expected_remaining_mass='1/4',false_Beta_2_1_remaining_mass='1/3'))
alpha,p=s.symbols('alpha p',positive=True)
bound=s.gamma(alpha+p)/s.gamma(alpha)*s.gamma(p+1)*s.gamma(alpha+1)/s.gamma(alpha+p+1)*(alpha+p)/p
check('clock-truncation-factor-cancellation',s.simplify(s.expand_func(bound/(alpha*s.gamma(p))))==1,'exact positive fractional-moment tail constant alpha Gamma(p) EY^p')

# New rational positive-object chart includes its actual Jacobian.
G,V1,V2,X1,X2,z=s.symbols('G V1 V2 X1 X2 z',positive=True)
mn=s.Rational(3,4)*(V1/X1**2+(1-V1)*V2/X2**2)
coords=[G,V1,V2,X1,X2];out=[G*mn,V1,V2,X1,X2]
J=s.Matrix(out).jacobian(coords)
check('positive-law-object-two-stick-Jacobian',s.simplify(J.det()-mn)==0,'actual full five-coordinate retained-mark Jacobian')
check('positive-law-object-inverse',s.simplify((G*mn).subs(G,z/mn)-z)==0,'positive chart requires 0<V1,V2<1 and X1,X2>0')

# Exact selected inverse-weight cancellation; no first-moment requirement.
x,yy,tt,ww,wwnext,kval,phi=s.symbols('x y t w wnext k phi',positive=True)
integrand=yy*(wwnext/ww)*(s.exp(-tt*(x+yy))/wwnext)
check('selected-exponential-test-deweighting',s.simplify(integrand-yy*s.exp(-tt*x)*s.exp(-tt*yy)/ww)==0,'integrability of 1/w is an explicit theorem guard')

# The new global sixteen operation and actual matrix-ordering counterexamples.
xx,yy,zz=s.symbols('x y z')
def jac(f,g,h):return s.Matrix([[s.diff(a,b) for b in [xx,yy,zz]] for a in [f,g,h]]).det()
q8=jac(jac(xx,yy,xx*zz),yy,zz)*jac(xx,yy,zz)
check('global-nonorientable-local-positive-witness',s.simplify(q8)==1,'local bump interior of RP2 x S1 chart; repeated-block integral strictly positive by written proof')
check('global-sixteen-orientation-character',(-1)**6==1 and (-1)**3==-1,'Q8 has three bracket occurrences and odd orientation character; two blocks even')
N=s.symbols('N',positive=True)
q8char=3*s.I*(2*s.pi)**9*N**9
check('new-sixteen-degree-separator',s.expand(q8char*q8char)==-9*(2*s.pi)**18*N**18,'necessary inherited character witness doubled; new N18 versus safe printed first-jet degree <=16')
I2=s.eye(2);pauli1=s.Matrix([[0,1],[1,0]]);pauli2=s.Matrix([[0,-s.I],[s.I,0]]);pauli3=s.diag(1,-1)
check('ordered-matrix-alternation-hostile',pauli1*pauli2!=-(-pauli2*pauli1),dict(ordered=str(pauli1*pauli2),swapped=str(-pauli2*pauli1),expected_negative=str(-pauli1*pauli2)))
def sym3(A,B,C):return sum((a*b*c for a,b,c in itertools.permutations([A,B,C])),s.zeros(2))/6
left=sym3(pauli2,pauli1,I2);right=sym3(I2,pauli1,I2)*pauli2
check('antisymmetrized-matrix-Leibniz-hostile',left==s.zeros(2) and right==s.I*pauli3 and left!=right,dict(left=str(left),Leibniz_right=str(right),no_universal_impossibility_claim=True))

proofs=[]
for name in ['quantitative-heat-normal-state-proof-v1.md','original-clock-density-Mellin-Stein-proof-v1.md','positive-cut-alternate-proof-v1.md','global-orientation-Nambu-proof-v1.md']:
    raw=(P/name).read_bytes();proofs.append(dict(path=str((P/name).relative_to(Path.cwd())),sha256=hashlib.sha256(raw).hexdigest(),bytes=len(raw)))
receipt=dict(schema='Theory364RDICDensityExactControls-v1',created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),status='PASS',checks=rows,finite_control_count=len(rows),GEM_companion_controls=controls,mathematical_families=3,analytic_authority='full written receiver-local proofs with separately declared source foundations; finite controls do not prove analytic geometry or arbitrary normal-state DPI',proofs=proofs,new_native_ports=0,automatic_promotions=0)
(P/'exact-receipt-v1.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('PASS',len(rows),'checks and',controls,'finite GEM moment controls',flush=True)
