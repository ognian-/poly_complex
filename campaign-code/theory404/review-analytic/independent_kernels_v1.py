"""Fresh local reconstructions; never imports or rewrites research constructors."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json, importlib.util, os

D=Path(__file__).resolve().parent
ROOT=D.parents[2]
os.chdir(ROOT)
ANA=ROOT/'campaign-code/theory404/analytic'
MARK=ROOT/'campaign-code/theory404/root/marking'
out={'schema':'Theory404IndependentAnalyticKernels-v1','automatic_promotions':0}
def pin(p):
    b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def imp(p,name):
    spec=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

seal_results=[]
for p in [ANA/'seal-v1.json',MARK/'seal-v1.json']:
    s=json.loads(p.read_text())
    for f in s['files']:
        b=Path(f['path']).read_bytes();assert len(b)==f['bytes'] and sha256(b).hexdigest()==f['sha256'],f['path']
    seal_results.append(dict(seal=pin(p),files_verified=len(s['files'])))
out['input_seals']=seal_results

# A changed resolvent request; independently derive its multipliers and trace.
af=json.loads((ROOT/'campaign-code/theory403/root-cantor/af-intertwining-v1.json').read_text())['stages']
for i in range(1,len(af)):
    a,b=af[i-1:i+1];coef=QQ(a['cylinders']*a['matrix_size'])/(b['cylinders']*b['matrix_size'])
    mm=matrix(ZZ,b['connecting_multiplicities'])
    assert all(coef*sum(mm.column(k))==1 for k in range(mm.ncols()))
service=imp(ANA/'af_resolvent_v1.py','af_review')
req=dict(schema='Theory404AFResolventRequest-v1',receiver='t403-full-simple-AF-stages',depth=3,rates=['2','5','13'],s='2/7')
ans=service.execute(req);multipliers=[QQ(1)]+[1/(1+QQ(2)*r/7) for r in [2,5,13]]
weights=list(map(QQ,ans['conditional_expectation_weights']))
assert [sum(weights[j:]) for j in range(4)]==multipliers
dims=[1]+[a['cylinders']*a['matrix_size']**2 for a in af[:3]]
assert QQ(ans['exact_Hilbert_resolvent_trace'])==1+sum((dims[j]-dims[j-1])*multipliers[j] for j in range(1,4))
out['AF']={'actual_retractions':len(af)-1,'changed_input':req,'response':ans,'finite_terminal_weight_retained':True,'bounded_rate_residual':'For lambda_n -> Lambda finite the missing telescoping mass is exp(-t Lambda) Id; resolvent mass is (1+s Lambda)^-1 Id.'}

# Actual Work2 generator is independently reconstructed directly from capacitance.
L=matrix(QQ,json.loads((ROOT/'campaign-code/theory398/root/marked-flux-metric-v1.json').read_text())['boundary_capacitance'])
nu=2*max(L.diagonal());P=identity_matrix(QQ,81)-L/nu
assert nu==QQ(122)/5 and all(v>=0 for v in P.list()) and all(sum(P.column(i))==1 for i in range(81))
assert nu*(P-identity_matrix(QQ,81))==-L
w=vector(QQ,[9]*40+[10]*41);w/=sum(w);defect=P*w-w
assert defect!=0
f=vector(QQ,[1,-1]+[0]*79);energy=f*L*f/81
assert energy==QQ(658)/2025
out['Work2']={'Poisson_rate':str(nu),'stationarity_defect_L1':str(sum(abs(v) for v in defect)),'energy':str(energy),'uniformization_identity':True,'610_clock_multiplier':str(610/nu)}

# Independent finite-entropy cylinder telescoping at changed depths.
entropy=[]
for N in [3,11,37]:
    p=[QQ(4)/(n*(n+1)*(n+2)) for n in range(1,N+1)]
    assert sum(p)==1-QQ(2)/((N+1)*(N+2))
    assert sum((n+1)*p[n] for n in range(N))==2-QQ(4)/(N+2)
    entropy.append({'N':N,'mass':str(sum(p)),'weighted_index_sum':str(sum((n+1)*p[n] for n in range(N)))})
out['entropy']={'changed_telescoping':entropy,'authority':'Exact finite sums plus written infinite divergence/Jeffreys reconstruction.'}

# Polynomial rather than exponent-bookkeeping checks at new thicknesses.
tor=[]
for m in [3,7,10]:
    PP=PolynomialRing(GF(3),'e');e=PP.gen();RR=PP.quotient(e**m,'u');u=RR.gen()
    F=lambda z:z**3
    cs=[RR(1),u**2]+[RR(0)]*8
    for i in range(1,10):
        d=u if i%2 else u**(m-1)
        assert d*cs[i]==cs[i-1]*F(d)
    tor.append({'m':m,'chain_squares':9,'positive_augmentation_maps_zero':all(c.lift()[0]==0 for c in cs[1:])})
out['Tor']=tor

print('PASS AF, Work2, finite entropy sums, changed Tor rings',flush=True)

# Exact GM check using extended Euclid at changed points, independently of the
# root constructor's interpolation inverse over the rational-function field.
K=CyclotomicField(5);w5=K.gen();TT=PolynomialRing(K,'tau');tau=TT.gen();Q=TT.fraction_field()
j=json.loads((MARK/'original-pham-gauss-manin-v1.json').read_text())
A=matrix(Q,[[sage_eval(v,locals={'tau':Q(tau),'zeta5':w5}) for v in row] for row in j['matrix']])
XX=PolynomialRing(K,'x');x=XX.gen();checks=[]
for t0 in [QQ(0),QQ(1)/2,QQ(1)]:
    roots=[(1-t0)*k+t0*w5**k for k in range(5)]
    f=prod(x-a for a in roots)
    ft=-sum((w5**k-k)*prod(x-roots[l] for l in range(5) if l!=k) for k in range(5))
    inv=f.derivative().inverse_mod(f)
    rows=[]
    for b in range(4):
        correction=(x**b*ft*inv)%f
        poly,rem=(-x**b*ft-3*correction.derivative()*f+correction*f.derivative()).quo_rem(3*f)
        assert rem==0 and poly.degree()<=3
        row=[poly[c] for c in range(4)]
        assert row==[A[b,c](t0) for c in range(4)]
        rows.append(row)
    checks.append({'tau':str(t0),'four_independent_reductions_match':True})
K30=CyclotomicField(30);w=K30.gen()
E=matrix(K30,4,20,lambda i,j:((w**6)**((i+1)*(j//5+1))-(w**6)**((i+1)*(j//5)))*((w**5)**(j%5+1)-(w**5)**(j%5))*(-2))
KB=matrix(ZZ,json.loads((ROOT/'campaign-code/theory396/geometry/k3-vanishing-cycles-v1.json').read_text())['actual_complement_basis_in_Pham_cycles'])
assert E.rank()==4 and (E*KB.transpose()).rank()==4
out['original_connection']={'specializations':checks,'endpoint_ranks':[E.rank(),(E*KB.transpose()).rank()],'method':'Extended Euclid specialized polynomial reduction; endpoint cyclotomic ranks independently rebuilt.'}
print('PASS independent exact GM reductions and endpoint rank',flush=True)

# One actual local step, but two independent coefficient recurrences.  The first
# expands A directly; the second uses q Y'=p Y as in the long certificate.
C=ComplexBallField(384);B=RealBallField(384);ii=C.gen(0);emb=K.hom([(2*C.pi()*ii/5).exp()],C,check=False)
S=matrix(QQ,4,lambda j,k:binomial(j,k)*(-2)**(j-k)/QQ(2)**j if k<=j else 0)
AA=S*A*S.inverse();N=32;h=-QQ(1)/512;r=4*abs(h);t0=QQ(1)/2
PS=PowerSeriesRing(C,'z',default_prec=N+1);z=PS.gen();CP=PolynomialRing(C,'z')
pol=lambda p:CP([emb(v) for v in p])
asr=matrix(PS,4,lambda i,j:PS(pol(AA[i,j].numerator())(C(t0)+z))/PS(pol(AA[i,j].denominator())(C(t0)+z)))
bs=[identity_matrix(C,4)]
for n in range(N):
    bs.append(sum((matrix(C,4,lambda i,j:asr[i,j][k])*bs[n-k] for k in range(n+1)),zero_matrix(C,4))/(n+1))
den=lcm(a.denominator() for a in AA.list());num=matrix(TT,4,lambda i,j:TT(AA[i,j]*den))
q=PS(pol(den)(C(t0)+z));pp=[[PS(pol(num[i,j])(C(t0)+z)) for j in range(4)] for i in range(4)]
cc=[identity_matrix(C,4)]
for n in range(1,N+1):
    rhs=sum((matrix(C,4,lambda i,j:pp[i][j][k])*cc[n-1-k] for k in range(min(n-1,max(p.degree() for p in num.list()))+1)),zero_matrix(C,4))
    rhs-=sum((q[k]*(n-k)*cc[n-k] for k in range(1,min(n-1,den.degree())+1)),zero_matrix(C,4))
    cc.append(rhs/(n*q[0]))
assert all((bs[n][i,j]-cc[n][i,j]).contains_zero() for n in range(N+1) for i in range(4) for j in range(4))
CI=ComplexIntervalField(384);RI=RealIntervalField(384);disk=C(CI(RI(-r,r),RI(-r,r)))
bounds=[]
for i in range(4):
    row=B(0)
    for k in range(4):
        pn=pol(AA[i,k].numerator())(C(t0)+CP.gen());qn=pol(AA[i,k].denominator())(C(t0)+CP.gen())
        assert not qn(disk).contains_zero()
        row+=abs(pn(disk)/qn(disk))
    bounds.append(row.upper())
M=B(max(bounds));error=(M*B(r)).exp()*B(QQ(1)/4)**(N+1)/(1-B(QQ(1)/4))
V=sum((bs[n]*C(h)**n for n in range(N+1)),zero_matrix(C,4))
out['local_ball_transport']={'tau':str(t0),'step':str(h),'Taylor_order':N,'bits':384,'two_recurrences_coefficient_overlap':True,'checked_coefficients':(N+1)*16,'disc_square_denominators_separated':True,'M':str(M),'Cauchy_entry_remainder':str(error),'constant_basis_restoration_checked':S.inverse()*S==identity_matrix(QQ,4),'maximum_exact_polynomial_degree':max([den.degree()]+[p.degree() for p in num.list()]),'full_512_step_replay':False,'scope':'Local changed point kernel reconstruction plus written global propagation/error proof review; overlap checks validate recurrence consistency, not an independent final period quadrature.'}
out['status']='PASS'
(D/'independent-kernels-output-v1.json').write_text(json.dumps(out,indent=2,default=lambda v:int(v) if isinstance(v,Integer) else str(v))+'\n')
print('PASS independent changed local complex-ball step',flush=True)
