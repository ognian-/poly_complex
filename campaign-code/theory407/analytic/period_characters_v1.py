"""Original b1/b3 endpoint integrals versus already certified horizontal Pham data."""
from sage.all import QQ,RealIntervalField,RealBallField,ComplexBallField,matrix,binomial
from pathlib import Path
import json,re,time,hashlib
D=Path(__file__).resolve().parent;ROOT=D.parents[2];R=RealIntervalField(256);B=RealBallField(256);C=ComplexBallField(256);ii=C.gen(0)
src=(ROOT/'campaign-code/theory406/analytic/original_period_detail_v1.py').read_text();ns={};exec(src[src.index('class Jet:'):src.index('def integrand')],{'R':R,'QQ':QQ},ns);Jet=ns['Jet']
# Jet methods resolve their class by the function globals.
Jet.__init__.__globals__['Jet']=Jet
def integrand(a,b,i,j,alpha):
    u=Jet(R(a,b),1);v=1-u;S=u**6+v**6
    # S>=1/32 analytically; subdivision enclosures are intersected with it.
    S.v=R(max(S.v.lower(),R(QQ(1)/32).lower()),S.v.upper())
    x=i+u**6*S**(-1);power=5+6*alpha
    out=6*u**power*v**power*S**(-2-2*alpha)*((x-2)*(QQ(1)/2))**j
    for k in range(5):
        if k not in [i,i+1]:out*=((x-k)if k<i else(k-x))**alpha
    return out
def integrate(i,j,alpha,N):
    val=R(0)
    for n in range(N):
        a,b=QQ(n)/N,QQ(n+1)/N;m=(a+b)/2;f=integrand(m,m,i,j,alpha).v/N
        err=abs(integrand(a,b,i,j,alpha).dd).upper()/(24*N**3);val+=f+R(-err,err)
    return val
def parse(s):
    m=re.fullmatch(r'(\[.*?\]|[^\[ ]+) \+ (\[.*?\]|[^\[ ]+)\*I',s)
    return C(B(m[1]))+ii*C(B(m[2]))if m else C(B(s))
def beta3(a,b,c):return B(a).gamma()*B(b).gamma()*B(c).gamma()/B(a+b+c).gamma()
S=matrix(QQ,4,lambda j,k:binomial(j,k)*(-2)**(j-k)/QQ(2)**j if k<=j else 0)
z5=(2*C.pi()*ii/5).exp();z6=(2*C.pi()*ii/6).exp();rows=[]
for b in [1,3]:
    alpha=QQ(b-2)/6;N=1024;start=time.perf_counter()
    # I row j, column interval; the upper-half-plane branch is globally coherent.
    absI=matrix(R,4,lambda j,i:integrate(i,j,alpha,N))
    Ic=matrix(C,4,lambda j,i:C(B(absI[j,i]))*(C.pi()*ii*alpha*(4-i)).exp())
    assert not Ic.det().contains_zero()
    file=ROOT/f'campaign-code/theory406/root/marking/original-character-b{b}-transport-v2.json';tr=json.loads(file.read_text());U=matrix(C,[[parse(x)for x in row]for row in tr['matrix']])
    phase=(C.pi()*ii*QQ(2-b)/6).exp()
    P1=matrix(C,4,20,lambda j,k:phase*beta3(QQ(j+1)/5,QQ(b+1)/6,QQ(1)/2)/30*(z5**((j+1)*(k//5+1))-z5**((j+1)*(k//5)))*(z6**((b+1)*(k%5+1))-z6**((b+1)*(k%5)))*(-2))
    P0=matrix(C,S)*U*P1
    coeff=Ic.inverse()*P0
    residual=Ic*coeff-P0;assert all(x.contains_zero()for x in residual.list())
    rows.append({'b':b,'alpha':str(alpha),'cells_per_integral':N,'midpoint_jet_calls':16*N,'interval_second_jet_calls':16*N,'wall_seconds':time.perf_counter()-start,
      'conditioned_absolute_integrals':[[[str(x.lower()),str(x.upper())]for x in row]for row in absI],
      'global_upper_branch_interval_phases':[f'exp(i*pi*{alpha*(4-i)})'for i in range(4)],
      'upper_period_matrix_determinant':str(Ic.det()),'analytic_change_of_basis_4_by20':[[str(x)for x in row]for row in coeff],
      'horizontal_Pham_input':{'path':str(file.relative_to(ROOT)),'sha256':hashlib.sha256(file.read_bytes()).hexdigest()},
      'certified_linear_comparison_contains_zero':True})
out={'schema':'Theory407OriginalCharacterEndpointComparison-v1','automatic_promotions':0,'checks':rows,
 'regularization':'x=i+u^6/[u^6+(1-u)^6]; transformed integrand6[u(1-u)]^(5+6alpha)S^(-2-2alpha)((x-2)/2)^j product_other|x-k|^alpha. b1 gives power4 and b3 gives power6; both have bounded second derivatives.',
 'global_branch':'Use sum_j Log(x-j) from the upper half-plane, so on interval i its imaginary part is(4-i)pi. This is a declared common upper-bank branch. The406 local independent branch used parity(i)pi; multiply it by exp(i*pi*alpha*((4-i)-(i mod2))) to obtain this branch.',
 'normalizations':'The horizontal root periods retain physical exp(i*pi*(2-b)/6), B3((j+1)/5,(b+1)/6,1/2)/30, exact zeta5 differences, zeta6^(b+1) differences and signed sheet factor-2. The comparison solves I_upper C=P_horizontal only after applying the same monomial-conditioning S to both sides.',
 'authority_boundary':'The certified complex coefficient matrix is an analytic comparison, not an integer/rational Betti identification or proof that upper-bank intervals are the horizontal Pham cycles. Formal residual containment alone is not a topological test; nonsingular certified I and inherited transport are the analytic inputs.',
 'cost_boundary':'32768 derivative-jet calls plus32768 midpoint-jet calls for both characters are recorded. The inherited512-step/order352 transports are reused inputs, not new computation or equal-cost rivals.',
 'remaining':['Identify actual oriented two-cycles/fiber chains behind the upper-bank interval basis and prove the topological marking relation.','Use root conic anti8 constructor/product target through its exact original coordinate map; complex comparison does not manufacture that map.','Moving-root interval branches, octic adapter and equal-primitive-cost optimization remain.'],'native_composable':False}
(D/'period-characters-output-v2.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS b1,b3 endpoint integrals and certified analytic horizontal comparisons')
