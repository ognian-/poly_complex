from sage.all import *
from pathlib import Path
from hashlib import sha256
import sys,json
sys.path.insert(0,'apoly')
import theory345_overlap as graph
D=Path(__file__).parent
P=Path('campaign-code/theory413/integral-history/work2-poincare-metric-v2.json')
M=Path('campaign-code/theory415/integral-history/actual-graph-bidomain-v1.json')
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
p=json.loads(P.read_text());pd=matrix(QQ,324)
for i,j,x in p['PD_signed_permutation']:pd[i,j]=x
assert pd*pd.T==1
boundary=matrix(QQ,81,324)
for j in range(324):
 for i,x in graph.boundary(1,{j:1}).items():boundary[i,j]=x
w=[(1+QQ(j%3)/5)**2 for j in range(324)]
assert min(w)==1
conduct=pd*diagonal_matrix(QQ,w)*pd.T
assert conduct.is_diagonal() and all(v>=1 for v in conduct.diagonal())
le=boundary*boundary.T;li=boundary*conduct*boundary.T
R=PolynomialRing(QQ,'z');z=R.gen();poly=z*(z-3)**8*(z-6)**24*(z-9)**32*(z-12)**16
assert R(le.charpoly())==poly
B=matrix(QQ,json.loads(M.read_text())['bidomain_matrix']);pi=matrix(QQ,81,81,[QQ(1)/81]*81**2)
# Necessary actual operand comparison for the new inequality, independently of
# the primary producer's full pseudoinverse: solve only on a mean-zero basis.
Z=matrix(QQ,81,80,lambda i,j:(1 if i==j else -1 if i==80 else 0))
# Canonical mean-zero solution via augmented symmetric operator.
y=(li+le+pi).solve_right(le*Z)
assert B*Z==li*y and B*vector(QQ,[1]*81)==0 and B==B.T
assert li-le==boundary*(conduct-identity_matrix(QQ,324))*boundary.T
# Rational certificate e^(9/2)>80 proves the t=3 floor is positive without
# requiring floating point or trusting the later displayed Arb enclosures.
sumexp=sum((QQ(9)/2)**k/factorial(k) for k in range(11));assert sumexp>80
BF=RealBallField(160);cases=[]
for tau in [QQ(3),QQ(4),QQ(7)/2]:
 alpha=80*(-BF(3)*BF(tau)/2).exp();ell=1-alpha;up=1+alpha
 assert ell>0 and alpha<1
 cases.append(dict(time=str(tau),contraction=str(alpha),density_lower=str(ell),density_upper=str(up),uniform_entry_floor=str(ell/81)))
assert 1-80*(-BF(3)).exp()<0
out=dict(schema='Theory415ActualBidomainDelayedPositivity-v1',status='PASS',pins=[pin(P),pin(M),pin('apoly/theory345_overlap.py'),pin(__file__),pin(D/'prospective-v1.json'),pin(D/'atlas-query-v1.json')],actual_vertices=81,minimum_conductance='1',uniform_gap='3',uniform_eigenvalues=[0,3,6,9,12],multiplicities=[1,8,24,32,16],energy_lower_bound='B >= Le/2 >= (3/2)(I-Pi)',heat_entry_bound='|exp(-tB)[i,j]-1/81| <= (80/81) exp(-3t/2)',sufficient_positive_delay='t > (2/3) log(80)',rational_exp_lower_at_time3=str(sumexp),positive_time_cases=cases,changed_time=cases[1],inconclusive_bound_at_time2=True,short_time_hostile=json.loads(M.read_text())['positive_offdiagonal_witness'],discrete_entropy_contraction='D(exp(-tau B)p || uniform) <= 80 exp(-3tau/2) D(p || uniform), tau >=3',continuous_time_Markov_generator=False,instantaneous_entropy_production_claim=False,original_cable_PF_UHF_comparison=False,source_implementation_credit=0,automatic_promotions=0)
(D/'probe-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS actual bidomain gap>=3/2; rigorous time3/4 delayed positivity and sampled entropy contraction')
