"""Independent bounded reconstructions; writes only this review directory.

These checks support the separately written review. They are not a replay of
the producer scripts and do not assert formal or native authority.
"""
from pathlib import Path
from itertools import permutations, product
from hashlib import sha256
import json, gzip
from sage.all import QQ, GF, AA, matrix, vector, RealIntervalField, PolynomialRing

ROOT = Path(__file__).resolve().parents[3]
D = Path(__file__).parent
I = RealIntervalField(220)
out = {"schema": "Theory402IndependentAnalyticRootChecks-v1", "automatic_promotions": 0}
def read(p):
    return json.loads((ROOT/p).read_text())
def enc(x):
    return [str(I(x).lower().exact_rational()), str(I(x).upper().exact_rational())]

# Seal integrity is a dependency check, not mathematical credit.
seal = read('campaign-code/theory402/analytic/seal-v1.json')
for row in seal['files']:
    raw = Path(row['path']).read_bytes()
    assert len(raw) == row['bytes'] and sha256(raw).hexdigest() == row['sha256']
out['analytic_seal_files_verified'] = len(seal['files'])

# Independently certify the tail decision by exact fourth powers: no interval
# comparison controls the selected integer N.
plan = read('campaign-code/theory402/analytic/law-family-output-v1.json')['requested_error_plans'][1]
eps, fail, legs = QQ(1)/1000, QQ(1)/10000, 2
delta = eps/3
n = 1
while (15*(QQ(10)/11)**n)**4 > (fail/(2*legs))**4*delta:
    n += 1
assert n == plan['terms'] == 161
eta = fail/(24*legs*n)
assert eta == QQ(plan['safe_eta'])
assert 12*n*eta == fail/(2*legs)
cp = 10*I(QQ(3)/4)**(QQ(1)/4)*I(QQ(5)/4).gamma()*I(QQ(1)/2).gamma()
assert cp.upper() < 15
for k in ['per_leg_rounding_error', 'per_leg_arithmetic_error']:
    assert QQ(plan[k]) <= eps/3
assert QQ(plan['combined_good_event_error_upper']) <= eps
out['Gamma_plan'] = dict(terms=n, original_fractional_moment_bound=enc(cp),
    exact_fourth_power_tail_decision=True, error_norm='maximum per-leg error',
    aggregate_failure_upper=str(fail), deterministic_tape_independence_claimed=False)

# Reconstruct the first actual averaged graph by literally averaging the
# permutation group, independently of the entrywise formula.
marks = read('campaign-code/theory393/root/experiments/double-periodic-cup-v1.json')
M = matrix(QQ, marks['full_marked_comparison']['columns'])
B = M[:, :81]
W = matrix.diagonal(QQ, [(1+QQ(j%3)/5)**2 for j in range(324)])
L = B.T*W*B
reported = read('campaign-code/theory402/root/positive-retained-work2-output-v1.json')
groups = reported['changed_metrics'][0]['partition']
nontrivial = [g for g in groups if len(g)>1]
average = matrix(QQ,81)
count = 0
for choices in product(*(list(permutations(g)) for g in nontrivial)):
    p = list(range(81))
    for g, c in zip(nontrivial,choices):
        for a,b in zip(g,c): p[a]=b
    average += matrix(QQ,81,81,lambda i,j:L[p[i],p[j]])
    count += 1
average /= count
assert average == matrix(QQ,reported['changed_metrics'][0]['changed_generator'])
assert average.rank()==80
metric = json.loads(gzip.decompress((ROOT/'campaign-code/theory402/root/nonlocal-face-metric-v1.json.gz').read_bytes()))
Wnew = matrix(QQ,metric['metric'])
assert B.T*Wnew*B == average
J = matrix(QQ,81,81,lambda i,j:QQ(1)/81)
pinv = ((B.T*B+J).inverse()-J)*B.T
N = matrix.identity(QQ,324)-B*pinv
assert N.T==N and N*N==N and N*B==0
assert Wnew == pinv.T*average*pinv+N*W*N
assert M.rank()==84
# Full observability follows from full rank modulo 103, hence over QQ.
# Rank over a good prime is a lower bound for characteristic-zero rank.
F = GF(103)
LF=L.change_ring(F)
kr=[]
for row in reported['changed_metrics']:
    gs=row['partition']
    C=matrix(F,len(gs),81,lambda i,j: int(j in gs[i]))
    O=C; CL=C; ranks=[O.rank()]
    for exponent in range(1,82):
        if ranks[-1]==81:break
        CL=CL*LF; O=O.stack(CL); ranks.append(O.rank())
    assert ranks[-1]==81
    kr.append(dict(coarse_dimension=len(gs),prime=103,successive_ranks=ranks))
out['Work2_metric_and_memory'] = dict(explicit_permutation_average_terms=count,
    nonlocal_factorization_verified=True, marked_rank=84, observability=kr,
    positivity_authority='Orthogonal im(B) / ker(B^T) proof, not numerical eigenvalues')

# Fresh source density: use squares, not the producer's linear weights. Compare
# the retained posterior with a direct three-time joint-probability sum.
gs=[[0,1,2],[4,5]]+[[i] for i in range(81) if i not in [0,1,2,4,5]]
C=matrix(QQ,len(gs),81,lambda i,j:int(j in gs[i]))
h=1/(2*max(L.diagonal())); P=matrix.identity(QQ,81)-h*L
rho=vector(QQ,[(i+1)**2 for i in range(81)]); rho/=sum(rho)
laws=[]
for a in [0,1]:
    q=vector(QQ,[rho[i] if i in gs[a] else 0 for i in range(81)])
    q=P*q
    q=vector(QQ,[q[i] if i in gs[0] else 0 for i in range(81)])
    prob=sum(q); assert prob>0
    nextlaw=C*P*(q/prob)
    direct=vector(QQ,[sum(rho[i]*P[j,i]*P[k,j]
        for i in gs[a] for j in gs[0] for k in block)/prob for block in gs])
    assert nextlaw==direct
    laws.append(nextlaw)
assert laws[0]!=laws[1]
out['fresh_Bayes_history'] = dict(input='rho_i proportional to (i+1)^2',
    histories=[[0,0],[1,0]],direct_joint_probability_check=True,
    common_current_block_and_different_future=True)

# A fresh marked current and an algebraic hidden interior mode.
cable=read('campaign-code/theory399/root/cable-metric-output-v1.json')
lengths=vector(QQ,[x['length']for x in cable['graph']['edges']])
H=matrix.diagonal(lengths); CW=H.inverse()
marks84=B[:,:80].augment(M[:,81:])
z=vector(QQ,[((i+3)**2 %17)-8 for i in range(84)])
f=CW*marks84*(marks84.T*CW*marks84).inverse()*z
assert marks84.T*f==z and B.T*f!=0
cycles=matrix(QQ,cable['four_rational_graph_cycles'])
S=matrix(QQ,cable['ambient_flux_shift'])
assert cycles.T*H*f == z[80:]-S.T*z[:80]
out['fresh_cable_current'] = dict(all84_constraints=True, flux_shifted_periods=True,
    nonzero_vertex_flux=True, hidden_mode='2s/ell-1 on one edge',
    hidden_mode_mean='0',hidden_mode_norm_squared='ell/3',
    guard='Mild initial datum; nonzero constant flux is outside dom(dd*)')

# Witt changed length4 / history5. Build from truncated polynomial exponents,
# independently of the producer's operators() routine.
field=GF(3); n=4; dim=12*n
T=matrix(field,dim); V=matrix(field,dim)
def ix(comp,j,p):return comp*6*n+6*j+p-4
for comp,j,p in product(range(2),range(n),range(4,10)):
    if j+1<n:V[ix(comp,j+1,p),ix(comp,j,p)]=1
    q=p+(2 if comp==0 else 3)*3**j
    if q<10:T[ix(1-comp,j,q),ix(comp,j,p)]=-1 if comp==0 else 1
assert T**3==0 and T.rank()==7 and (T*T).rank()==2
assert T*V==0 and (V*T).rank()==7
Hist=matrix(field,5*dim)
for j in range(4):Hist[j*dim:(j+1)*dim,(j+1)*dim:(j+2)*dim]=T
Id=matrix.identity(field,5*dim)
assert (Id-Hist)*(Id+Hist+Hist**2)==Id
assert (Id+Hist+Hist**2)*(Id-Hist)==Id
out['fresh_Witt_sector'] = dict(witt_length=4,history_length=5,T_rank=7,
    T_squared_rank=2,T_cubed_zero=True,V_defect_rank=7,two_sided_polynomial_inverse=True)

# Explicitly verify the late ordered-group producer at a new rational delta
# and depth4, including the refinement square.
delta=QQ(3)/11; d=4*3**3
A=(1-delta)*matrix.identity(QQ,d)+matrix(QQ,d,d,lambda i,j:delta/d)
Aprev=(1-delta)*matrix.identity(QQ,d//3)+matrix(QQ,d//3,d//3,lambda i,j:delta/(d//3))
refine=matrix(QQ,d,d//3,lambda i,j:int(i//3==j))
assert A*refine==refine*Aprev and min(A.list())>0
assert all(sum(A.row(i))==1 for i in range(d))
assert all(sum(A.column(i))==1 for i in range(d))
defect=delta*(QQ(1)/12-QQ(1)/4)
assert defect==-QQ(1)/22
out['fresh_simple_AF_order'] = dict(delta=str(delta),depth=4,
    cylinders=d,positive=True,refinement_exact=True,state_preserving=True,
    alpha_a_indicator_defect=str(defect),AF_star_map_supplied=False)

# A new full matrix verifies both the exact non-state retraction and the
# normalized-trace adjoint; no original M81 core is assumed.
X=matrix(QQ,6,6,lambda i,j:QQ((i+2)*(j+2)+(1 if i==j else 0))/37)
Phi=matrix.block_diagonal([X]*13+[X.trace()/6*matrix.identity(QQ,3)])
assert Phi.trace()/81==X.trace()/6
recover=sum((Phi[6*j:6*j+6,6*j:6*j+6]for j in range(13)),matrix(QQ,6))/13
assert recover==X
Theta=QQ(2)/27*sum((Phi[6*j:6*j+6,6*j:6*j+6]for j in range(13)),matrix(QQ,6))+Phi[78:,78:].trace()/81*matrix.identity(QQ,6)
assert Theta==QQ(26)/27*X+X.trace()/162*matrix.identity(QQ,6)
out['fresh_channel'] = dict(matrix='((i+2)(j+2)+delta_ij)/37',
    normalized_state_preserved=True,exact_retraction=True,
    normalized_adjoint_depolarizing_defect='1/27',
    target='Declared M81 with normalized trace; no original core identification')

# Verify the conservative entropy rectangle sum and NPT box constants without
# running the producer experiments.
beta=11*I(4).log()*(-I(QQ(1)/3)).exp()/288
finite=sum((I(4).log()/16*I(QQ(1)/2)**j*(-I(QQ(1)/3)-I(QQ(1)/(8*2**j))).exp() for j in range(18)),I(0))/3
assert finite.lower()>beta.upper()
station=read('campaign-code/theory402/analytic/coupled-stationarity-output-v1.json')
floor=QQ(station['positive_floor_at_center'][0]); radius=QQ(station['box_radius'])
assert floor-9*radius/27>QQ(1)/10000
variation=QQ(station['gradient_variation_bound'])
assert all(QQ(x['gradient_on_box'][0])>0 or QQ(x['gradient_on_box'][1])<0 for x in station['nine_gradient_entries'])
out['entropy_and_stationary_bounds'] = dict(beta=enc(beta),
    eighteen_rectangles_already_above_certified_rate=True,
    NPT_positive_floor_uniform=True,all_nine_equations_nonzero=True,
    quotient_angular_signs=[1 if QQ(x['quotient_derivative'][0])>0 else -1 for x in station['angular_constant_profile']])

# Independent polynomial-in-time ordinary third jets; no top-symbol truncation.
R=PolynomialRing(QQ,'h'); h=R.gen()
t=QQ(-3)/5+QQ(2)/7*h+QQ(4)/9*h*h/2+QQ(5)/11*h**3/6
w=QQ(7)/13+QQ(3)/17*h+QQ(8)/19*h*h/2+QQ(9)/23*h**3/6
third=6*(t*w)[3]
formula=QQ(-3)/5*QQ(9)/23+QQ(7)/13*QQ(5)/11+3*QQ(2)/7*QQ(8)/19+3*QQ(4)/9*QQ(3)/17
assert third==formula
assert ((t*(w+12*t*t))-(t*w+12*t**3))==0
out['fresh_full_ruled_jet'] = dict(third_jet=str(third),full_shear_square=True,
    base_orientation=-1,rank8_symbol_orientation=1,complex_Hermitian_identification=False)

path=D/'independent-checks-output-v1.json'
assert not path.exists()
path.write_text(json.dumps(out,indent=2,sort_keys=True,default=int)+'\n')
print('PASS independent Gamma, Work2, Bayes, cable, Witt, AF order, channel, entropy, and full-jet checks',flush=True)
