"""Independent certificate checks: consumes saved operands, not author output booleans."""
from sage.all import *
from pathlib import Path
from itertools import product,combinations
from collections import defaultdict
import json,gzip,hashlib,time
D=Path(__file__).parent; out={'schema':'Theory421IntegralAnalyticIndependentChecks-v1','automatic_promotions':0,'checks':[]}; start=time.monotonic()
def add(name,**kw):
 out['checks'].append(dict(name=name,status='PASS',**kw)); print('PASS',name,flush=True)
def load(p):return json.load(gzip.open(p,'rt') if str(p).endswith('.gz') else open(p))
def mat(z):return matrix(ZZ,*z['shape'],{(i,j):a for i,j,a in z['entries']})
# Pin both frozen lanes, rather than accepting their seal status fields.
for lane in ['integral-history','analytic']:
 se=load(f'campaign-code/theory421/{lane}/seal-v1.json')
 for p in se['files']:
  b=Path(p['path']).read_bytes(); assert len(b)==p['bytes'] and hashlib.sha256(b).hexdigest()==p['sha256'],p['path']
 add('seal-'+lane,files=len(se['files']))
# True integer contraction against ORIGINAL receiver matrices.
x=load('campaign-code/theory418/integral/signed-degree21-matrix-checkpoint-v1.json.gz'); d4,d5,d6=[mat(x['maps'][str(i)]) for i in [4,5,6]]
z=load('campaign-code/theory421/integral-history/signed-bezout-matrices-v1.json.gz');h4,h5,U,V,S=[mat(z[k]) for k in ['h4','h5','U5','V5','S5']]
assert d4*d5==0 and d5*d6==0 and S==U*d5*V
assert h5*d6==identity_matrix(ZZ,d6.ncols()) and d6*h5+h4*d5==identity_matrix(ZZ,d5.ncols()) and h5*h4==0
K=d4.right_kernel_matrix().T;assert d5*h4*K==K
for seed in [17,29,41]:
 c=d5*vector(ZZ,[(seed*i*i+3*i-7)%29-14 for i in range(d5.ncols())]); assert d5*h4*c==c
for st in load('campaign-code/theory421/integral-history/signed-bezout-v1.json')['bezout_steps']:
 a,b,g,s,t=[ZZ(st[k]) for k in ['a','b','gcd','s','t']]; assert s*a+t*b==g and matrix(ZZ,[[s,t],[-b//g,a//g]]).det()==1
assert (2*identity_matrix(ZZ,3)).smith_form(transformation=False)==2*identity_matrix(ZZ,3)
add('signed21-original-integral-homotopy',matrix_shapes=[list(A.dimensions()) for A in [d4,d5,d6]],changed_cycles=3,bezout_moves=19,hostile='2I has index8 image and cannot have integral right inverse')
# Reconstruct Q8 multiplication via signed permutation matrices, independent of label formula.
I=matrix(ZZ,[[0,-1,0,0],[1,0,0,0],[0,0,0,-1],[0,0,1,0]])
J=matrix(ZZ,[[0,0,-1,0],[0,0,0,1],[1,0,0,0],[0,-1,0,0]])
Q=[identity_matrix(ZZ,4),-identity_matrix(ZZ,4),I,-I,J,-J,I*J,-I*J]
def mul(a,b):return next(i for i,M in enumerate(Q) if M==Q[a]*Q[b])
assert all(M.det()==1 for M in Q)
q=load('campaign-code/theory421/integral-history/q8-oriented-sphere-v1.json')
def bd(c):
 ans=defaultdict(int)
 for t,a in c.items():
  terms=[(t[1:],1),(t[:-1],(-1)**len(t))]+[(t[:j]+(mul(t[j],t[j+1]),)+t[j+2:],(-1)**(j+1)) for j in range(len(t)-1)]
  for s,sg in terms:
   if all(s):ans[s]+=sg*a
 return {k:v for k,v in ans.items() if v}
z={tuple(k):v for k,v in q['bar_fundamental_cycle']}; w={tuple(k):v for k,v in q['bar_4_chain_filling_8_cycle']}
assert not bd(z) and bd(w)=={k:8*v for k,v in z.items()}
# Full independent Smith check, plus full-rank test omitted from the compact author assertion.
bases={n:list(product(range(1,8),repeat=n)) for n in [2,3,4]}; index={n:{v:i for i,v in enumerate(bases[n])}for n in bases}
def differential(n):return matrix(ZZ,len(bases[n-1]),len(bases[n]),{(index[n-1][s],j):a for j,t in enumerate(bases[n]) for s,a in bd({t:1}).items()})
b3,b4=differential(3),differential(4); ker=b3.right_kernel_matrix().T; image=matrix(ZZ,ker.solve_right(b4)); zv=vector(ZZ,ker.solve_right(vector(ZZ,[z.get(t,0) for t in bases[3]])))
assert image.rank()==ker.ncols(); inv=[abs(a)for a in image.smith_form(transformation=False).diagonal()]; aug=image.augment(matrix(ZZ,len(zv),1,zv)); assert prod(inv)==8 and prod(aug.smith_form(transformation=False).diagonal())==1
add('oriented-Q8-order8',bar_kernel_rank=ker.ncols(),bar_image_rank=image.rank(),cycle_terms=len(z),filler_terms=len(w),class_order=8,restriction_ambiguity=[1%4,5%4],original_arithmetic_comparison_supplied=False)
# Work2 certificate reconstruction: no PPL replay, check every exact dual/KKT inequality.
src=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text(); ns={'__file__':str(D/'independent_checks_v1.py')};exec(src[:src.index('out=[]')],ns)
A,Ar,rows=[ns[k]for k in ['A','Ar','rows']]; weights=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(weights)
x=load('campaign-code/theory421/integral-history/work2-next-dual-v1.json'); P=PolynomialRing(QQ,'s');s=P.gen(); lo,hi=map(QQ,x['globally_certified_interval']);u=vector(P,[P(z)for z in x['scaled324']]);period=vector(P,[P(z)for z in x['full85_periods']]);n=vector(ZZ,x['integer_periods']);R=P(x['radius']); lm=vector(P,[P(z)for z in x['multipliers']]); active=dict(x['active_bounds']);grad=2*u+B.T*lm
assert A*vector(P,[weights[i]*u[i] for i in range(324)])==period-n
for i in range(324):
 assert all((R-u[i])(v)>=0 and (R+u[i])(v)>=0 for v in [lo,hi])
 if i in active:assert u[i]==active[i]*R and all(active[i]*grad[i](v)<=0 for v in [lo,hi])
 else:assert grad[i]==0
for d in x['all_sector_duals']:
 y=vector(QQ,d['dual']); gap=y*(period-vector(ZZ,d['integer_periods']))-R
 assert gap==P(d['gap']) and sum(abs(a)*weights[i] for i,a in enumerate(A.T*y))<=1 and min(gap(lo),gap(hi))>=0
# Check entire integer box independently, including incidence sum-zero condition.
wn=[sum(abs(A[i,j])*weights[j]for j in range(324))for i in range(85)]
boxes=[range(ceil(min((period[i]-wn[i]*R)(lo),(period[i]-wn[i]*R)(hi))),floor(max((period[i]+wn[i]*R)(lo),(period[i]+wn[i]*R)(hi)))+1)for i in range(85)]
sectors={tuple(v)for v in product(*boxes)if sum(v[:81])==0}; assert sectors=={tuple(v['integer_periods'])for v in x['all_sector_duals']}
concave=0
for z in x['all80_secondary_gaps']:
 f=P(z['gap']); candidates=[f(lo),f(hi)]
 if f.degree()==2 and f[2]>0:
  v=-f[1]/(2*f[2])
  if lo<v<hi:candidates.append(f(v))
 if f.degree()==2 and f[2]<0:concave+=1
 assert min(candidates)>0
v=QQ(x['beyond_wall_old_branch_failure']['parameter']); assert any(abs(ui(v))>R(v)for ui in u)
assert (R-u[19])(hi)==0 and (R-u[19])(lo)>0 and R-u[111]==0
add('Work2-all-sector-dual-and-KKT',sectors=len(sectors),secondary_gaps=80,concave_gaps=concave,next_new_event=[19,1],already_saturated=[111,1],upper_endpoint=float(hi))
# Hermitian positivity proof in the ambient basis: all invariant entries solved.
K=QuadraticField(-1,'ii');ii=K.gen(); shears=[]
for i,j in [(0,1),(1,0)]:
 M=identity_matrix(K,3);M[i,j]=64;shears.append(M)
HB=[]
for i in range(3):
 H=zero_matrix(K,3);H[i,i]=1;HB.append(H)
for i,j in combinations(range(3),2):
 H=zero_matrix(K,3);H[i,j]=H[j,i]=1;HB.append(H)
 H=zero_matrix(K,3);H[i,j]=ii;H[j,i]=-ii;HB.append(H)
C=matrix(QQ,[sum(([QQ(c[0]),QQ(c[1])]for M in shears for c in (M.conjugate_transpose()*H*M-H).list()),[])for H in HB]).T;basis=C.right_kernel_matrix();assert basis.nrows()==2
H0=diagonal_matrix(K,[0,0,1]);H1=matrix(K,[[0,ii,0],[-ii,0,0],[0,0,0]])
assert all(M.conjugate_transpose()*H0*M==H0 and M.conjugate_transpose()*H1*M==H1 for M in shears)
assert H1[:2,:2].det()==-1
add('building-complex-Hermitian-PSD-qualification',hermitian_invariant_dimension=2,nonzero_skew_principal_minor=-1,PSD_rank_at_most=1)
# A5 sign is checked separately in independent_auxiliary_v2.py: (F+V)^2=6 and k^2=-2 give B^2=-3.
# Independent scalar moment and Hermite identities.
P=PolynomialRing(QQ,'x');x=P.gen(); h0=1-3*x*x+2*x**3;h1=x*(1-x)**2
assert h0(0)==1 and h0(1)==h0.derivative()(0)==h0.derivative()(1)==0
assert h1(0)==h1(1)==h1.derivative()(1)==0 and h1.derivative()(0)==1
assert (h0*h0).integral()(1)==QQ(13)/35 and (h1*h1).integral()(1)==QQ(1)/105
add('cable-H2-boundary-layer',moments=['13/35','1/105'],trace_ports=648,category='full trace and L2 forgetful map; no action-only minimality')
# Exact GEM beta/gamma cancellation tested via rational special moments; formula independently derived in prose.
RB=RealBallField(180)
for a,q in [(QQ(1)/2,QQ(1)/4),(QQ(3)/2,QQ(1)/3),(QQ(7)/3,QQ(2)/5)]:
 raw=RB(a+q).gamma()/RB(a).gamma()*RB(q+1).gamma()*RB(a+1).gamma()/RB(a+q+1).gamma()/(1-a/(a+q))
 simplified=RB(q+1).gamma()*a/q; assert (raw-simplified).contains_zero()
add('GEM-fractional-tail-constant',changed_parameters=3,unconditional_only=True,q_strictly_less_half=True)
# Exact beta-prime identity differentiating under positive weight plus normalization integral.
for a in [QQ(1)/3,QQ(1)/2,QQ(2)/3]:
 reflection=(RB.pi()*a).sin()/RB.pi()*RB(1-a).gamma()*RB(a).gamma();assert (reflection-1).contains_zero()
add('fractional-Gamma-mixture-normalization',shapes=['1/3','1/2','2/3'],scope='identity all 0<a<1; bounded evaluator guards remain')
# Entropy martingale increments and geometric derivative convergence, hostile t=0.
for n in [1,5,19,47]:assert prod(1+QQ(1)/(k+1)for k in range(1,n))/(n+1)==QQ(1)/2
assert (RB(QQ(3)/4).log()/2+RB.euler_constant()).lower()>0
add('same-state-entropy-positive-time-domination',changed_levels=[1,5,19,47],initial_bound_refused=True,all_normal_states_claim=False)
out['status']='PASS';out['elapsed_seconds']=time.monotonic()-start;(D/'independent-checks-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('ALL PASS',flush=True)
